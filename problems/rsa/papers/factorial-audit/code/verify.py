#!/usr/bin/env python3
"""Reproduce bounded checks for the factorial/binomial complexity audit.

Author: Dom the Developer

This is a fixed-fixture mathematical verifier, not a factoring command-line
interface. It accepts no arguments. Every test modulus is generated from known
small primes, or is an explicitly named example from the audited thread.
Expected factors are used to check identities; no runtime measurements are made.

Run from any directory:
    python3 path/to/factorial-audit/code/verify.py

The script writes ../artifacts/verification.json and complexity-scales.csv.
Only the Python standard library is required.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path
import platform
import sys
from collections import Counter


PRIME_BOUND = 199
BIT_SIZES = (64, 80, 128, 256, 512, 1024, 2048, 4096)
CHECK_COUNTS: Counter[str] = Counter()


def require(condition: bool, group: str, context: object) -> None:
    """Count a completed mathematical check, failing on its first violation."""
    if not condition:
        raise AssertionError(f"{group}: {context!r}")
    CHECK_COUNTS[group] += 1


def fixed_small_primes() -> list[int]:
    return [
        n
        for n in range(2, PRIME_BOUND + 1)
        if all(n % d != 0 for d in range(2, math.isqrt(n) + 1))
    ]


def correction(n: int) -> int:
    """A(n) = n! / (floor(n/2)!)^2, using its integer binomial form."""
    m = n // 2
    return math.comb(2 * m, m) * (n if n % 2 else 1)


def modular_interval_product(start: int, stop: int, modulus: int) -> int:
    accumulator = 1
    for integer in range(start, stop + 1):
        accumulator = accumulator * integer % modulus
    return accumulator


def factorial_valuation(n: int, prime: int) -> int:
    result = 0
    while n:
        n //= prime
        result += n
    return result


def binomial_gcd_from_known_factors(q: int, p: int, m: int) -> int:
    """Reference valuation calculation; q and p are known fixture factors."""
    result = 1
    for prime, multiplicity in Counter((q, p)).items():
        valuation = (
            factorial_valuation(2 * m, prime)
            - 2 * factorial_valuation(m, prime)
        )
        result *= prime ** min(multiplicity, valuation)
    return result


def dyadic_valuation_reference(B: int, prime: int, j: int) -> int:
    """Sum the j-th bits of floor(B / prime**a), for a >= 1."""
    total = 0
    prime_power = prime
    while prime_power <= B:
        total += ((B // prime_power) >> j) & 1
        prime_power *= prime
    return total


def scientific_from_log10(log10_value: float) -> str:
    exponent = math.floor(log10_value)
    mantissa = 10 ** (log10_value - exponent)
    return f"{mantissa:.9f}e{exponent:+d}"


def complexity_scales() -> list[dict[str, object]]:
    """Leading structural scales at N approximately 2**b, not timings."""
    rows = []
    log2 = math.log(2)
    for b in BIT_SIZES:
        ln_N = b * log2
        gnfs_ln = (64 / 9) ** (1 / 3) * ln_N ** (1 / 3) * math.log(ln_N) ** (2 / 3)
        rows.append(
            {
                "b": b,
                "direct_factorial_log2_scale": b / 2,
                "direct_factorial_scale": scientific_from_log10(b / 2 * math.log10(2)),
                "dense_batch_log2_scale": b / 4,
                "dense_batch_scale": scientific_from_log10(b / 4 * math.log10(2)),
                "gnfs_heuristic_leading_log2_scale": round(gnfs_ln / log2, 12),
                "gnfs_heuristic_leading_scale": scientific_from_log10(gnfs_ln / math.log(10)),
            }
        )
    return rows


def verify_small_domain() -> dict[str, object]:
    primes = fixed_small_primes()
    factorials = [math.factorial(n) for n in range(PRIME_BOUND + 1)]
    stats: Counter[str] = Counter()
    window_widths: Counter[str] = Counter({
        "width_b_successes": 0,
        "width_b_failures": 0,
        "width_b_squared_successes": 0,
        "width_b_squared_failures": 0,
    })
    first_omitted_odd_correction_failure = None

    for qi, q in enumerate(primes):
        for p in primes[qi:]:
            N = p * q
            B = math.isqrt(N)
            b = N.bit_length()
            context = {"N": N, "q": q, "p": p, "B": B}
            stats["semiprime_fixtures"] += 1
            stats["prime_squares" if p == q else "distinct_prime_pairs"] += 1
            if N % 2 == 0:
                stats["even_semiprimes"] += 1

            require(math.gcd(N, factorials[B]) == q, "factorial_gcd", context)
            require(math.gcd(N, factorials[B] % N) == q, "factorial_residue_gcd", context)

            sequence = []
            n = B
            while n >= 2:
                sequence.append(n)
                n //= 2
            selectors = [correction(n) for n in sequence]
            weighted = math.prod(value ** (1 << j) for j, value in enumerate(selectors))
            unweighted = math.prod(selectors)
            require(weighted == factorials[B], "dyadic_factorial_identity", context)
            require(math.gcd(N, unweighted) == q, "dyadic_product_gcd", context)
            gcds = [math.gcd(N, value) for value in selectors]
            require(q in gcds, "dyadic_successful_selector_exists", context)
            require(all(value in (1, q) for value in gcds), "dyadic_individual_gcd_values", context)

            for j, n in enumerate(sequence):
                require(
                    correction(n) * factorials[n // 2] ** 2 == factorials[n],
                    "individual_correction_identity",
                    {**context, "n": n},
                )
                for prime in sorted(set((q, p))):
                    valuation = (
                        factorial_valuation(n, prime)
                        - 2 * factorial_valuation(n // 2, prime)
                    )
                    require(
                        valuation == dyadic_valuation_reference(B, prime, j),
                        "dyadic_binary_valuation_identity",
                        {**context, "prime": prime, "j": j},
                    )

            if p < 4 * q:
                stats["balanced_fixtures_p_lt_4q"] += 1
                require(gcds[0] == q, "balanced_first_selector", context)
                require(all(value == 1 for value in gcds[1:]), "balanced_later_selectors", context)
                denominator = factorials[B // 2] ** 2
                require(math.gcd(N, denominator) == 1, "balanced_denominator_invertible", context)
                quotient_mod_N = (factorials[B] % N) * pow(denominator, -1, N) % N
                require(quotient_mod_N == correction(B) % N, "balanced_valid_modular_division", context)

            for m in range(1, B // 2 + 1):
                actual = math.gcd(N, math.comb(2 * m, m))
                expected = binomial_gcd_from_known_factors(q, p, m)
                require(actual == expected, "binomial_gcd_valuation_reference", {**context, "m": m})

            # Exhaust every endpoint-window width from 0 through B. Separate
            # b and b^2 checks also cover widths larger than B on tiny inputs.
            for w in range(B + 1):
                residue = modular_interval_product(max(2, B - w), B, N)
                gcd_value = math.gcd(N, residue)
                expected = q if B % q <= w else 1
                require(gcd_value == expected, "terminal_window_exact_criterion", {**context, "w": w})
                stats["window_successes" if gcd_value == q else "window_failures"] += 1
            for w in (b, b * b):
                residue = modular_interval_product(max(2, B - w), B, N)
                gcd_value = math.gcd(N, residue)
                require(gcd_value == (q if B % q <= w else 1), "polynomial_width_criterion", {**context, "w": w})
                key = f"width_{'b' if w == b else 'b_squared'}_{'successes' if gcd_value == q else 'failures'}"
                window_widths[key] += 1
                if p - q <= 2 * w:
                    require(gcd_value == q, "terminal_window_close_gap_guarantee", {**context, "w": w})

            without_odd_corrections = math.prod(math.comb(2 * (n // 2), n // 2) for n in sequence)
            if math.gcd(N, without_odd_corrections) != q:
                stats["fixtures_losing_factor_without_odd_corrections"] += 1
                if first_omitted_odd_correction_failure is None:
                    first_omitted_odd_correction_failure = context

    require(len(primes) == 46, "fixed_domain_count", "46 primes <= 199")
    require(stats["semiprime_fixtures"] == 1081, "fixed_domain_count", "46 * 47 / 2 pairs")
    return {
        "prime_bound": PRIME_BOUND,
        "primes": primes,
        "domain": "All unordered pairs (q,p) of primes with 2 <= q <= p <= 199, including squares. This is not every semiprime below 199^2.",
        "statistics": dict(sorted(stats.items())),
        "polynomial_width_statistics": dict(sorted(window_widths.items())),
        "first_fixture_losing_factor_if_odd_corrections_are_omitted": first_omitted_odd_correction_failure,
    }


def verify_named_examples() -> dict[str, object]:
    N, q, p = 657263, 409, 1607
    B, b = math.isqrt(N), N.bit_length()
    w = b * b
    residue = modular_interval_product(max(2, B - w), B, N)
    require(N == q * p, "named_window_example", "given factorization")
    require((b, B, w, residue, math.gcd(N, residue)) == (20, 810, 400, 269751, 1), "named_window_example", "expected outputs")
    require(B - w == 410 and q < B - w and 2 * q > B, "named_window_example", "interval excludes neighboring multiples")

    C, crt_N, L = math.comb(20, 10), 437, math.prod((2, 3, 5, 7, 11))
    representative = C % L
    require((C, L, representative) == (184756, 2310, 2266), "named_crt_example", "expected coefficient and representative")
    require(L > crt_N, "named_crt_example", "combined modulus exceeds N")
    require((math.gcd(crt_N, C), math.gcd(crt_N, representative)) == (19, 1), "named_crt_example", "gcd is not preserved")
    for modulus in (2, 3, 5, 7, 11):
        require(C % modulus == representative % modulus, "named_crt_residues", modulus)

    nonmonotone = [math.gcd(39, math.comb(2 * m, m)) for m in (1, 2, 3)]
    require(nonmonotone == [1, 3, 1], "named_nonmonotone_example", nonmonotone)

    large_q, large_p = 721321683461, 909593556701
    large_N = large_q * large_p
    large_B = math.isqrt(large_N)
    large_H = (large_B + 1) // 2
    degree = 954598
    require((large_N, large_N.bit_length(), large_B) == (656109555584843877422161, 80, 810005898487), "reported_80_bit_arithmetic_only", "product and square root")
    require((large_H, large_H // degree, large_H % degree) == (405002949244, 424265, 428774), "reported_80_bit_arithmetic_only", "block counts")

    return {
        "terminal_window_counterexample": {
            "N": N, "known_q": q, "known_p": p, "b": b, "B": B, "w": w,
            "interval": [B - w, B], "modular_product": residue, "gcd": 1,
            "neighboring_q_multiples": [q, 2 * q],
        },
        "crt_counterexample": {
            "N": crt_N, "C": C, "small_moduli": [2, 3, 5, 7, 11],
            "L": L, "C_mod_L": representative, "gcd_N_C": 19,
            "gcd_N_representative": 1,
        },
        "nonmonotone_binomial_predicate": {"N": 39, "m_values": [1, 2, 3], "gcds": nonmonotone},
        "reported_80_bit_example_arithmetic_only": {
            "N": large_N, "given_q": large_q, "given_p": large_p,
            "b": large_N.bit_length(), "B": large_B, "odd_factor_count": large_H,
            "reported_polynomial_degree": degree, "full_blocks": large_H // degree,
            "tail_length": large_H % degree,
            "scope": "Checks multiplication, bit length, integer square root and block counts only. Does not rerun factor recovery, primality certification, benchmark timings or memory measurements.",
        },
    }


def main() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("This fixed-fixture verifier accepts no command-line arguments.")
    small_domain = verify_small_domain()
    examples = verify_named_examples()
    scales = complexity_scales()
    output_dir = Path(__file__).resolve().parents[1] / "artifacts"
    output_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "title": "Bounded reproducibility appendix: factorial/binomial complexity audit",
        "author": "Dom the Developer",
        "status": "PASS",
        "failed_checks": 0,
        "total_checks": sum(CHECK_COUNTS.values()),
        "checks_by_group": dict(sorted(CHECK_COUNTS.items())),
        "python_version": platform.python_version(),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "limitations": [
            "Finite exact-arithmetic checks supplement the mathematical proofs; they do not prove universal statements or an asymptotic runtime.",
            "The fixtures use known generating factors for expected answers. No general factoring benchmark is performed.",
            "No runtime or memory claims are measured here. Historical benchmark figures in the thread remain unverified by this appendix.",
            "The script accepts no input moduli and provides no arbitrary-target factoring interface.",
        ],
        "definitions": {
            "N": "p*q for primes q<=p",
            "b": "N.bit_length()",
            "B": "floor(sqrt(N))",
            "A(n)": "n! / (floor(n/2)!)^2; equals C(n,n/2) for even n and n*C(n-1,(n-1)/2) for odd n",
            "dyadic_sequence": "n_j=floor(B/2^j), retaining n_j>=2",
            "terminal_product": "product of integers j from max(2,B-w) through B, reduced modulo N",
            "window_success_criterion": "gcd(N,terminal_product)=q iff B mod q <= w",
        },
        "small_domain": small_domain,
        "named_examples": examples,
        "complexity_scales": {
            "interpretation": "Structural leading scales at the boundary proxy N=2^b. Actual b-bit inputs satisfy 2^(b-1)<=N<2^b. Values are neither measured runtimes nor calibrated operation counts.",
            "direct_factorial": "2^(b/2), suppressing arithmetic costs",
            "dense_batch": "2^(b/4), suppressing polynomial factors in b",
            "gnfs_heuristic": "exp((64/9)^(1/3)*(b*ln(2))^(1/3)*(ln(b*ln(2)))^(2/3)); the o(1) term is omitted",
            "gnfs_caveat": "Heuristic asymptotic leading expression only. It does not give a proven worst-case bound, an elapsed-time forecast, or a NIST security-strength estimate.",
            "rows": scales,
        },
    }
    json_path = output_dir / "verification.json"
    json_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    csv_path = output_dir / "complexity-scales.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(scales[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(scales)
    print(f"PASS: {report['total_checks']} checks over {small_domain['statistics']['semiprime_fixtures']} small prime-pair fixtures and fixed examples.")
    print(f"Wrote {json_path.name} and {csv_path.name}; no timings measured.")


if __name__ == "__main__":
    main()
