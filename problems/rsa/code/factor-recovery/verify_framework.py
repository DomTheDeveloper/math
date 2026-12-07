"""Exact, bounded mathematical audit of modular and binomial factor selectors.

Run: python verify_framework.py
Uses the Python standard library only. Enumerates all semiprimes below 2**16,
and checks named toy counterexamples. This is a verification harness, not a
claimed polynomial-time general factoring implementation. Known prime factors
are used only to check the identities, hypotheses, and returned answers.
"""
from __future__ import annotations

import bisect
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import platform
import time

ROOT = Path(__file__).resolve().parent
LIMIT = (1 << 16) - 1


def primes_up_to(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for r in range(2, math.isqrt(limit) + 1):
        if flags[r]:
            flags[r * r::r] = b"\x00" * ((limit - r * r) // r + 1)
    return [r for r in range(2, limit + 1) if flags[r]]


def valuation(x: int, prime: int) -> int:
    count = 0
    while x % prime == 0:
        x //= prime
        count += 1
    return count


def binomial_valuation(m: int, prime: int) -> int:
    total, power = 0, prime
    while power <= 2 * m:
        total += (2 * m) // power - 2 * (m // power)
        power *= prime
    return total


def dyadic_valuation(B: int, j: int, prime: int) -> int:
    total, power = 0, prime
    while power <= B:
        total += ((B // power) >> j) & 1
        power *= prime
    return total


def product_mod(lower: int, upper: int, modulus: int) -> int:
    residue = 1
    for value in range(lower, upper + 1):
        residue = residue * value % modulus
    return residue


def terminal_window(N: int, c: int = 2) -> dict:
    """N-only evaluation; universal success is NOT asserted.

    For semiprimes q<=p, success is guaranteed if p-q<=2*b**c.
    The return may be 1 when this promise is absent.
    """
    B = math.isqrt(N)
    b = N.bit_length()
    w = b**c
    lower = max(2, B - w)
    residue = product_mod(lower, B, N)
    return {"N": N, "bits": b, "B": B, "w": w,
            "lower": lower, "upper": B, "terms": B - lower + 1,
            "residue": residue, "gcd": math.gcd(N, residue)}


def run() -> dict:
    start = time.perf_counter()
    primes = primes_up_to(LIMIT // 2)
    cases = []
    for i, q in enumerate(primes):
        if q * q > LIMIT:
            break
        end = bisect.bisect_right(primes, LIMIT // q)
        cases.extend((q * p, q, p) for p in primes[i:end])
    cases.sort()
    counts = Counter()
    failures = []

    def check(name: str, condition: bool, context=None) -> None:
        counts[name] += 1
        if not condition:
            failures.append({"check": name, "context": context})

    max_B = math.isqrt(LIMIT)
    factorials = [math.factorial(n) for n in range(max_B + 1)]
    A = [factorials[n] // factorials[n // 2]**2
         for n in range(max_B + 1)]
    central = [math.comb(2 * m, m) for m in range(max_B // 2 + 1)]
    chains = {}
    selectors = {}
    uncorrected = {}

    for B in range(2, max_B + 1):
        chain, n = [], B
        while n >= 2:
            chain.append(n)
            n //= 2
        chains[B] = chain
        selectors[B] = math.prod(A[n] for n in chain)
        uncorrected[B] = math.prod(central[n // 2] for n in chain)
        weighted = math.prod(A[n] ** (1 << j) for j, n in enumerate(chain))
        check("weighted_factorial_identity", weighted == factorials[B], B)
        m = B // 2
        upper = math.prod(range(m + 1, B + 1))
        odd = math.prod(range(1, B + 1, 2))
        check("upper_half_identity", upper == (1 << m) * odd, B)
        for r in primes[:bisect.bisect_right(primes, B)]:
            for j, n in enumerate(chain):
                check("dyadic_bit_valuation",
                      valuation(A[n], r) == dyadic_valuation(B, j, r),
                      {"B": B, "j": j, "prime": r})

    nonmonotone = []
    omitted_odd = []
    balanced_count = close_gap_count = full_prefix_windows = 0
    linear_gap_count = linear_window_successes = 0
    squares = even = 0
    for N, q, p in cases:
        B = math.isqrt(N)
        squares += q == p
        even += q == 2
        context = {"N": N, "q": q, "p": p}
        check("factorial_selector", math.gcd(N, factorials[B]) == q, context)
        check("dyadic_selector", math.gcd(N, selectors[B]) == q, context)
        check("upper_half_selector",
              math.gcd(N, math.prod(range(B // 2 + 1, B + 1))) == q,
              context)
        if N % 2:
            check("odd_prefix_selector",
                  math.gcd(N, math.prod(range(1, B + 1, 2))) == q,
                  context)
        if p < 4 * q:
            balanced_count += 1
            check("balanced_one_selector", math.gcd(N, A[B]) == q, context)
            check("balanced_only_first_selector",
                  all(math.gcd(N, A[n]) == 1 for n in chains[B][1:]),
                  context)
        if math.gcd(N, uncorrected[B]) != q:
            omitted_odd.append(N)

        seen_factor = False
        has_descent = False
        for m in range(1, B // 2 + 1):
            actual = math.gcd(N, central[m])
            predicted = q ** min(2 if p == q else 1,
                                 binomial_valuation(m, q))
            check("central_valuation_gcd", actual == predicted,
                  {"N": N, "m": m, "q": q, "p": p})
            has_descent |= seen_factor and actual == 1
            seen_factor |= actual == q
        if has_descent:
            nonmonotone.append(N)

        window = terminal_window(N)
        full_prefix_windows += window["lower"] == 2
        check("toy_window_observation", window["gcd"] == q, context)
        if p - q <= 2 * window["w"]:
            close_gap_count += 1
            check("promised_window_selector", window["gcd"] == q, context)

        # A narrower window produces both successes and failures in this domain.
        # This checks the exact criterion without relying on full-prefix coverage.
        narrow = terminal_window(N, c=1)
        linear_window_successes += narrow["gcd"] == q
        check("window_exact_criterion", (narrow["gcd"] == q)
              == (B % q <= narrow["w"]), context)
        if p - q <= 2 * narrow["w"]:
            linear_gap_count += 1
            check("linear_promised_window_selector", narrow["gcd"] == q, context)

    lifting = []
    for base, max_k, inputs in [(2, 12, [35, 39, 437]),
                                (5, 5, [39, 437])]:
        for N in inputs:
            for k in range(1, max_k + 1):
                modulus = base**k
                pairs = [(a, N * pow(a, -1, modulus) % modulus)
                         for a in range(1, modulus) if a % base]
                check("local_pair_count",
                      len(pairs) == (base - 1) * base**(k - 1),
                      {"N": N, "base": base, "k": k})
                for a, z in pairs:
                    children = [(a + u * modulus, z + v * modulus)
                                for u in range(base) for v in range(base)
                                if ((a + u * modulus) * (z + v * modulus)
                                    - N) % (base * modulus) == 0]
                    check("local_children_count", len(children) == base,
                          {"N": N, "base": base, "k": k, "a": a, "z": z})
                    if base == 2:
                        rhs = ((N - a * z) // modulus) % 2
                        check("binary_lift_equation",
                              all(((aa - a) // modulus + (zz - z) // modulus)
                                  % 2 == rhs for aa, zz in children),
                              {"N": N, "k": k, "a": a, "z": z})
                if N == inputs[0]:
                    lifting.append({"base": base, "k": k,
                                    "ordered_pairs": len(pairs),
                                    "children_per_pair": base})

    witnesses = {}
    witnesses["nonmonotone"] = {
        "N": 39, "q": 3, "p": 13, "B": 6,
        "rows": [{"m": m, "coefficient": central[m],
                  "gcd": math.gcd(39, central[m])} for m in [1, 2, 3]]}
    check("witness_nonmonotone",
          [r["gcd"] for r in witnesses["nonmonotone"]["rows"]] == [1, 3, 1])

    witnesses["higher_prime_power"] = {
        "N": 159, "q": 3, "p": 53, "m": 6,
        "coefficient": central[6], "gcd": math.gcd(159, central[6]),
        "valuation_terms": [12 // 3 - 2 * (6 // 3),
                            12 // 9 - 2 * (6 // 9)]}
    check("witness_higher_prime_power",
          witnesses["higher_prime_power"]["gcd"] == 3
          and witnesses["higher_prime_power"]["valuation_terms"] == [0, 1])

    witnesses["unsafe_filter_intersection"] = {
        "N": 69, "q": 3, "p": 23, "B": 8,
        "upper_half": [5, 6, 7, 8], "odd_upper_half": [5, 7],
        "upper_gcd": math.gcd(69, 5 * 6 * 7 * 8),
        "odd_upper_gcd": math.gcd(69, 5 * 7)}
    check("witness_filter_intersection",
          witnesses["unsafe_filter_intersection"]["upper_gcd"] == 3
          and witnesses["unsafe_filter_intersection"]["odd_upper_gcd"] == 1)

    witnesses["uncertified_window"] = terminal_window(409 * 1607)
    witnesses["uncertified_window"].update(q=409, p=1607,
                                          factor_gap=1607 - 409)
    prime_set = set(primes)
    check("witness_window_primality", 409 in prime_set and 1607 in prime_set)
    check("witness_window_failure",
          witnesses["uncertified_window"]["gcd"] == 1
          and witnesses["uncertified_window"]["lower"] == 410
          and witnesses["uncertified_window"]["upper"] == 810)

    witnesses["near_square_ratio_window"] = terminal_window(409 * 1657)
    witnesses["near_square_ratio_window"].update(q=409, p=1657, k=2)
    check("witness_ratio_window_primality", 1657 in prime_set)
    check("witness_ratio_window_success",
          witnesses["near_square_ratio_window"]["gcd"] == 409
          and 4 * 409 <= 1657 <= 4 * 409 + 4 * 400
          and 1657 - 409 > 2 * 400 and 409 > 400 + 1)

    C, L = math.comb(20, 10), 2 * 3 * 5 * 7 * 11
    witnesses["crt_representative"] = {
        "N": 437, "coefficient": C, "crt_modulus": L,
        "representative": C % L, "true_gcd": math.gcd(437, C),
        "representative_gcd": math.gcd(437, C % L)}
    check("witness_crt_failure", L > 437 and math.gcd(437, C) == 19
          and math.gcd(437, C % L) == 1)

    # Bounded checks of k*C(N,k)=N*C(N-1,k-1), with 1<=k<N.
    for N, q, p in cases:
        if N >= 256:
            break
        for k in range(1, N):
            C = math.comb(N, k)
            g = math.gcd(N, k)
            check("binomial_row_identity", k * C == N * math.comb(N - 1, k - 1),
                  {"N": N, "k": k})
            if g == 1:
                check("coprime_index_row_obstruction", C % N == 0,
                      {"N": N, "k": k})

    return {
        "scope": "Exact mathematical verification, not a general factoring complexity claim",
        "domain": {"max_N": LIMIT, "semiprimes": len(cases),
                   "squares": squares, "even": even,
                   "balanced_p_lt_4q": balanced_count,
                   "gap_p_minus_q_le_2_b_squared": close_gap_count,
                   "gap_p_minus_q_le_2_b": linear_gap_count},
        "checks": dict(counts),
        "failures": failures,
        "observations": {
            "nonmonotone_sequences": len(nonmonotone),
            "first_nonmonotone_N": nonmonotone[0],
            "odd_correction_needed_cases": len(omitted_odd),
            "first_missing_odd_correction_N": omitted_odd[0],
            "windows_covering_entire_2_to_B": full_prefix_windows,
            "linear_width_window_successes": linear_window_successes,
            "window_small_input_warning":
                "All quadratic-width windows in the exhaustive N<=65535 domain cover the entire factorial range; their success cannot establish scaling."
        },
        "lifting": lifting,
        "counterexamples": witnesses,
        "runtime_seconds": time.perf_counter() - start,
        "environment": {"python": platform.python_version(),
                        "platform": platform.platform()},
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "factor_independence_note":
            "Generating factors are used for validation and promise classification. "
            "The terminal-window evaluator receives N and c only. "
            "Valuation formulas with a supplied prime are checkers, not N-only solvers."
    }


if __name__ == "__main__":
    result = run()
    output = ROOT / "verification-results.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(output), "domain": result["domain"],
                      "checks": result["checks"],
                      "observations": result["observations"],
                      "failure_count": len(result["failures"]),
                      "runtime_seconds": result["runtime_seconds"]}, indent=2))
    raise SystemExit(bool(result["failures"]))
