"""Audit evaluator limitations on known toy prime pairs of at most 16 bits.

Author: Dom the Developer. This is an arithmetic consistency audit.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from functools import lru_cache
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
RSA = HERE.parents[1]
IMPL = HERE / "implementation"
sys.path.insert(0, str(IMPL))
from factor_recovery import solve  # noqa: E402

MAX_N = (1 << 16) - 1
OUT = RSA / "artifacts" / "factor-recovery" / "evaluation-limits"


def prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


@lru_cache(maxsize=None)
def correction(n: int) -> int:
    return comb(n, n // 2) if n % 2 == 0 else n * comb(n - 1, n // 2)


def valuation(n: int, r: int) -> int:
    v = 0
    while n % r == 0:
        n //= r
        v += 1
    return v


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    counts = dict.fromkeys([
        "balanced_odd_prime_pairs", "square_pairs", "tail_indices",
        "window_cutoff_cases", "predicted_window_misses",
        "bounded_solver_failures_predicted_and_observed",
        "explicit_output_bound_cases", "assertions"], 0)

    def check(condition: bool, label: str) -> None:
        counts["assertions"] += 1
        if not condition:
            raise AssertionError(label)

    primes = [r for r in range(3, 1024, 2) if prime(r)]
    for q in primes:
        if q * q > MAX_N:
            break
        for p in primes:
            if p < q or p >= 4 * q or p * q > MAX_N:
                continue
            N = p * q
            assert N.bit_length() <= 16
            B, h = isqrt(N), isqrt(N) // 2
            A, D, F = correction(B), factorial(h) ** 2, factorial(B)
            counts["balanced_odd_prime_pairs"] += 1
            counts["square_pairs"] += p == q
            check(h < q, "balanced half bound")
            check(A * D == F, "exact quotient identity")
            check(gcd(N, D) == 1, "denominator is a unit")
            check(A % N == (F % N) * pow(D, -1, N) % N, "modular quotient")
            check(gcd(N, A) == q, "first selector gcd")
            check(valuation(A, q) == 1, "small-prime valuation")
            if p != q:
                check(valuation(A, p) == 0, "large-prime valuation")
            check(gcd(N, prod(range(h + 1, B + 1))) == q, "upper-half selector")
            tail, n = [], h
            while n > 1:
                counts["tail_indices"] += 1
                tail.append(correction(n))
                check(gcd(N, correction(n)) == 1, "tail selector unit")
                check(gcd(N, n) == 1, "tail correction unit")
                n //= 2
            check(gcd(N, prod(tail)) == 1, "aggregate tail unit")
            for w in range(9):
                if (w + 1) ** 2 >= q:
                    continue
                counts["window_cutoff_cases"] += 1
                low = max(2, B - w)
                win = gcd(N, prod(range(low, B + 1)))
                check((win == q) == (p - q <= 2 * w + 2), "exact gap cutoff")
                if p - q <= 2 * w + 2:
                    continue
                counts["predicted_window_misses"] += 1
                check(win == 1, "predicted window miss")
                check(all(gcd(N, j) == 1 for j in range(low, B + 1)), "window units")
                check(gcd(N, B) == 1, "first odd correction")
                cap = min(20, q - 1)
                result = solve(N, width=w, max_terms=w + 1, exact_limit=cap, batch_size=2)
                check(result["status"] == "UNRESOLVED", "predicted code limitation")
                check(result["window"]["complete"], "toy window complete")
                check(result["window"]["product_gcd"] == 1, "toy window gcd")
                check(not result["dyadic"]["first_selector_evaluated"], "first term skipped")
                counts["bounded_solver_failures_predicted_and_observed"] += 1

    for n in range(257):
        A = correction(n)
        check(2 ** n <= (n + 1) * A, "explicit output lower bound")
        check(A <= (n + 1) * 2 ** n, "explicit output upper bound")
        counts["explicit_output_bound_cases"] += 1
    check(gcd(77, correction(4)) == gcd(77, correction(2)) == 1 and
          gcd(77, 2 * correction(4) + correction(2)) == 7, "addition escapes unit closure")

    N, q, p, cap, width = 11413, 101, 113, 20, 4
    B, rows, n, j = isqrt(N), [], isqrt(N), 0
    while n > 1:
        rows.append({"j": j, "index": n, "selector_gcd": gcd(N, correction(n)),
                     "evaluated_at_cap_20": n <= cap})
        n //= 2
        j += 1
    record = {
        "title": "Finite audit of factor-selector evaluation limitations",
        "author": "Dom the Developer",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "PASS", "maximum_input": MAX_N, "maximum_input_bits": 16,
        "known_prime_pairs_used_for_audit": True, "counts": counts,
        "toy_solver_settings": {"widths": list(range(9)), "selector_cap": "min(20, q - 1)",
                                "max_terms": "width + 1", "batch_size": 2},
        "toy_example": {"N": N, "q": q, "p": p, "B": B, "width": width, "cap": cap,
                        "window_gcd": gcd(N, prod(range(B-width, B+1))), "dyadic_rows": rows},
        "source_sha256": {"verify_evaluation_limits.py": sha256(Path(__file__)),
                           "implementation/factor_recovery.py": sha256(IMPL / "factor_recovery.py")},
        "scope": "Finite arithmetic and bounded-code consistency checks; not a universal proof, "
                 "security certification, or cryptographic-size factorization. The coprimality, "
                 "cancellation, and gap contracts are proved in EvaluationLimits.lean; valuation "
                 "and output-size statements have paper arguments and these finite checks. "
                 "Predicted solver failures use the custom toy settings, not the default cap.",
    }
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / "toy-verification.json"
    target.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "counts": counts, "output": str(target)}, indent=2))


if __name__ == "__main__":
    main()
