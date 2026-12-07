#!/usr/bin/env python3
"""Bounded, reproducible toy checks for prefix non-coprime counts.

Author: Dom the Developer
The fixed inputs are products of distinct odd primes below 100.
This program does not accept a cryptographic target or run an unbounded search.
Factor knowledge is used to construct and audit the toy controls, while each
prefix count and residue-based decoder receives only public n and k.
"""

from __future__ import annotations

import json
import platform
import sys
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
from time import perf_counter


PRIME_BOUND = 100
MODULI = (2, 3, 4, 6, 8, 12, 24, 32, 48, 64)
CLASSIFICATION_BOUND = 300


def small_primes() -> list[int]:
    return [
        n for n in range(3, PRIME_BOUND)
        if all(n % d for d in range(2, isqrt(n) + 1))
    ]


def prefix_count(n: int, k: int) -> int:
    """N-only direct evaluation of B_N(floor(n/k))."""
    assert k >= 2
    return sum(gcd(a, n) > 1 for a in range(1, n // k + 1))


def remainder_sums(n: int, k: int) -> set[int]:
    """All sums allowed by unit residues r*s == n (mod k)."""
    assert k >= 2 and gcd(n, k) == 1
    return {
        r + (n * pow(r, -1, k)) % k
        for r in range(1, k)
        if gcd(r, k) == 1
    }


def nontrivial_pair_from_sum(n: int, s: int) -> tuple[int, int] | None:
    delta = s * s - 4 * n
    if delta < 0:
        return None
    d = isqrt(delta)
    if d * d != delta or (s - d) % 2:
        return None
    p, q = (s + d) // 2, (s - d) // 2
    if q <= 1 or p * q != n:
        return None
    return p, q


def verify() -> dict:
    started = perf_counter()
    primes = small_primes()
    controls = list(combinations(primes, 2))
    setup_seconds = perf_counter() - started

    prefix_checks = unit_checks = singleton_sets = 0
    max_candidates = gcd_tests = residue_positions = 0
    square_tests = special_24_checks = 0
    prefix_seconds = residue_seconds = verification_seconds = 0.0
    candidate_histogram: dict[str, int] = {}

    for q, p in controls:
        n = p * q
        cached_counts = {}
        for k in MODULI:
            tic = perf_counter()
            b = prefix_count(n, k)
            prefix_seconds += perf_counter() - tic
            cached_counts[k] = b
            gcd_tests += n // k

            tic = perf_counter()
            assert b == p // k + q // k
            assert p + q == k * b + (p % k) + (q % k)
            prefix_checks += 1
            verification_seconds += perf_counter() - tic

            if gcd(n, k) != 1:
                continue

            tic = perf_counter()
            sums = remainder_sums(n, k)
            candidates = {k * b + t for t in sums}
            residue_seconds += perf_counter() - tic
            residue_positions += k - 1

            tic = perf_counter()
            assert p + q in candidates
            good = {
                pair for s in candidates
                if (pair := nontrivial_pair_from_sum(n, s)) is not None
            }
            square_tests += len(candidates)
            assert good == {(p, q)}
            assert (len(sums) == 1) == (24 % k == 0 and n % k == k - 1)
            unit_checks += 1
            singleton_sets += len(candidates) == 1
            max_candidates = max(max_candidates, len(candidates))
            key = str(len(candidates))
            candidate_histogram[key] = candidate_histogram.get(key, 0) + 1
            verification_seconds += perf_counter() - tic

        if n % 24 == 23:
            tic = perf_counter()
            assert p + q == 24 * (cached_counts[24] + 1)
            special_24_checks += 1
            verification_seconds += perf_counter() - tic

    tic = perf_counter()
    valid_moduli = [
        m for m in range(2, CLASSIFICATION_BOUND + 1)
        if all((a * a - 1) % m == 0
               for a in range(1, m) if gcd(a, m) == 1)
    ]
    assert valid_moduli == [2, 3, 4, 6, 8, 12, 24]

    # Check the full singleton criterion on every unit product class in each
    # modulus through 300, independently of the semiprime cohort.
    singleton_classification_checks = 0
    for m in range(2, CLASSIFICATION_BOUND + 1):
        for n in range(1, m):
            if gcd(n, m) != 1:
                continue
            singleton = len(remainder_sums(n, m)) == 1
            assert singleton == (24 % m == 0 and n == m - 1)
            singleton_classification_checks += 1
    classification_seconds = perf_counter() - tic

    examples = []
    example_prefix_gcd_tests = 0
    for n in (77, 143, 323, 527):
        b = prefix_count(n, 24)
        example_prefix_gcd_tests += n // 24
        item = {"N": n, "N_mod_24": n % 24,
                "prefix_endpoint": n // 24, "prefix_count": b}
        if n % 24 == 23:
            s = 24 * (b + 1)
            item["derived_sum"] = s
            item["derived_pair"] = nontrivial_pair_from_sum(n, s)
            assert item["derived_pair"] is not None
        examples.append(item)

    assert len(controls) == 276
    assert prefix_checks == 2760
    assert unit_checks == 2645
    assert singleton_sets == 854
    assert max_candidates == 15
    assert gcd_tests == 824454
    assert residue_positions == 51244

    return {
        "author": "Dom the Developer",
        "scope": "Fixed toy cohort; no cryptographic challenge inputs",
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "prime_bound_exclusive": PRIME_BOUND,
        "distinct_odd_prime_pairs": len(controls),
        "minimum_product": min(p * q for q, p in controls),
        "maximum_product": max(p * q for q, p in controls),
        "moduli": list(MODULI),
        "prefix_identity_checks": prefix_checks,
        "unit_residue_recovery_checks": unit_checks,
        "singleton_candidate_sets": singleton_sets,
        "maximum_candidates_in_cohort": max_candidates,
        "candidate_count_histogram": candidate_histogram,
        "special_mod24_checks": special_24_checks,
        "prefix_gcd_tests_in_cohort": gcd_tests,
        "residue_positions_considered_in_unit_cases": residue_positions,
        "candidate_discriminant_tests": square_tests,
        "classification_bound_inclusive": CLASSIFICATION_BOUND,
        "self_inverse_unit_moduli": valid_moduli,
        "singleton_classification_checks": singleton_classification_checks,
        "example_prefix_gcd_tests": example_prefix_gcd_tests,
        "examples": examples,
        "seconds": {
            "setup": setup_seconds,
            "prefix_counting": prefix_seconds,
            "residue_construction": residue_seconds,
            "cohort_verification": verification_seconds,
            "finite_classification_check": classification_seconds,
            "total": perf_counter() - started,
        },
        "status": "PASS",
        "limitations": [
            "Finite checks support but do not replace the written proofs.",
            "Direct prefix counting uses one gcd test for each prefix position.",
            "Time includes local runtime effects and is not a performance claim.",
            "No general polynomial-time factoring or cryptographic-scale success is claimed.",
            "The moduli-dividing-24 classification is established prior mathematics.",
        ],
    }


if __name__ == "__main__":
    result = verify()
    output = Path(__file__).with_name("results.json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "prefix_identity_checks": result["prefix_identity_checks"],
        "unit_residue_recovery_checks": result["unit_residue_recovery_checks"],
        "singleton_classification_checks": result["singleton_classification_checks"],
        "results": str(output.resolve()),
    }, sort_keys=True))
