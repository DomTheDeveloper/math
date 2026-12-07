#!/usr/bin/env python3
"""Bounded arithmetic audit for the factor-sum note.

Author: Dom the Developer.
This verifier uses only tiny educational examples, never challenge targets.
The N-only count function deliberately accepts N <= 10,000 only.
"""

from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import json


def is_prime_small(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def count_from_n(n: int) -> int:
    if not 2 <= n <= 10_000:
        raise ValueError("This educational verifier is limited to N <= 10,000.")
    return sum(gcd(a, n) > 1 for a in range(1, n + 1))


def decode_count(n: int, count: int) -> tuple[int, int]:
    s = count + 1
    delta = s * s - 4 * n
    if delta < 0:
        raise ValueError("Invalid discriminant.")
    d = isqrt(delta)
    if d * d != delta or (s - d) % 2:
        raise ValueError("The supplied count does not decode to integer roots.")
    p, q = (s + d) // 2, (s - d) // 2
    if q <= 1 or p * q != n:
        raise ValueError("No nontrivial factor pair.")
    return p, q


def main() -> None:
    primes = [n for n in range(2, 100) if is_prime_small(n)]
    tested = 0
    gcd_tests = 0
    mixture_checks = 0
    max_n = 0
    for q, p in combinations(primes, 2):
        n, s, d = p * q, p + q, p - q
        count = count_from_n(n)
        gcd_tests += n
        assert count == s - 1
        assert n - count == (p - 1) * (q - 1)
        assert decode_count(n, count) == (p, q)
        assert sum([q] * p) == n == sum([p] * q)
        assert q * s + d * q == 2 * n
        assert s * s - d * d == 4 * n
        for a in range(q + 1):
            for b in range(p + 1):
                mixture_checks += 1
                assert (a * p + b * q == n) == (
                    (a, b) == (q, 0) or (a, b) == (0, p)
                )
        tested += 1
        max_n = max(max_n, n)

    assert count_from_n(49) == 7
    assert count_from_n(49) != 7 + 7 - 1
    bad_77 = [a for a in range(1, 78) if gcd(a, 77) > 1]
    assert bad_77 == [
        7, 11, 14, 21, 22, 28, 33, 35, 42,
        44, 49, 55, 56, 63, 66, 70, 77,
    ]
    result = {
        "author": "Dom the Developer",
        "scope": "All distinct-prime pairs with both primes below 100",
        "status": "passed",
        "pair_count": tested,
        "maximum_N": max_n,
        "maximum_product_bits": max_n.bit_length(),
        "count_gcd_tests": gcd_tests,
        "mixed_sum_equivalence_checks": mixture_checks,
        "count_inputs": ["N"],
        "factors_used_only_for_control_generation_and_verification": True,
        "example_77": {
            "noncoprime_integers": bad_77,
            "count": len(bad_77),
            "totient": 77 - len(bad_77),
            "derived_factor_sum": len(bad_77) + 1,
            "decoded_pair": list(decode_count(77, len(bad_77))),
        },
        "square_case_49": {
            "count": 7,
            "distinct_prime_identity_applicable": False,
        },
        "performance_claim": "No cryptographic-scale or asymptotic improvement claimed",
    }
    output = Path(__file__).with_name("verification.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
