#!/usr/bin/env python3
"""Supplementary fixed interval fixtures. Author: Dom the Developer."""

from __future__ import annotations

import json
import sys
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter_ns

# Import the verified arithmetic helpers without writing import caches or
# running the original harness. Original results and timings stay untouched.
sys.dont_write_bytecode = True
from verify_toy_identities import (  # noqa: E402
    PRIMES, Profile, block_product, flint, multipoint_values, nmod_poly,
    product_tree,
)


def stride_two_product(modulus, first, count, profile):
    """Evaluate first*(first+2)*... with monic product/remainder trees.

    No factor labels are used. All callers below are fixed toy fixtures.
    """
    if count == 0:
        return 1, 0
    width = isqrt(count)
    width += width * width < count
    full_blocks, tail = divmod(count, width)
    with profile.phase("stride_two_polynomial_build") as counters:
        leaves = [nmod_poly([2 * j, 1], modulus) for j in range(width)]
        polynomial = product_tree(leaves, counters).polynomial
    points = [first + 2 * width * j for j in range(full_blocks)]
    values = multipoint_values(polynomial, points, modulus, profile)
    # Check each full block independently, before any final zero can mask it.
    for point, value in zip(points, values, strict=True):
        assert value == prod(point + 2 * j for j in range(width)) % modulus
    with profile.phase("stride_two_block_tail_aggregation") as counters:
        residue = 1
        for value in values:
            residue = residue * value % modulus
            counters["scalar_modular_multiplications"] += 1
        for j in range(full_blocks * width, count):
            residue = residue * (first + 2 * j) % modulus
            counters["scalar_modular_multiplications"] += 1
    assert count == full_blocks * width + tail
    return residue, len(values)


def odd_interval(modulus, cutoff, upper, profile):
    first = (cutoff + 1) | 1
    count = max(0, (upper - first) // 2 + 1)
    residue, blocks = stride_two_product(modulus, first, count, profile)
    terms = list(range(first, upper + 1, 2))
    with profile.phase("direct_odd_product_reference"):
        assert residue == prod(terms) % modulus
    assert len(terms) == count
    return residue, terms, blocks


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Run without arguments; only fixed small fixtures are supported.")
    profile = Profile()
    odd_rows, even_rows, regressions = [], [], []
    block_values = 0
    start = perf_counter_ns()
    for q, p in combinations(PRIMES, 2):
        modulus, upper = p * q, isqrt(p * q)
        assert modulus <= 3127 and q <= upper < p
        if q == 2:
            assert gcd(modulus, 2) == 2
            even_rows.append({"N": modulus, "known_p": p, "known_q": q, "gcd_N_2": 2})
            continue
        cutoff = upper // 3
        residue, terms, blocks = odd_interval(modulus, cutoff, upper, profile)
        block_values += blocks
        divisor = gcd(modulus, residue)
        assert divisor == q  # Known labels used only as expected answers.
        assert len(terms) <= (upper + 2) // 3
        odd_rows.append({"N": modulus, "known_p": p, "known_q": q, "S": upper,
                         "cutoff": cutoff, "odd_term_count": len(terms), "gcd": divisor,
                         "all_integer_upper_half_term_count": upper - upper // 2})

    # Exact rational cutoffs above the sharp constants. All examples use the
    # same 17-prime corpus; no approximation to floor(c*S) is used.
    for mode, q, p, numerator, denominator in (
        ("all_integers", 11, 43, 21, 40),
        ("all_integers", 13, 47, 11, 20),
        ("all_integers", 5, 19, 3, 5),
        ("odd_only", 7, 59, 7, 20),
        ("odd_only", 5, 43, 5, 14),
        ("odd_only", 3, 23, 3, 8),
    ):
        assert q in PRIMES and p in PRIMES and q < p
        modulus, upper = p * q, isqrt(p * q)
        cutoff = numerator * upper // denominator
        assert cutoff >= q
        if mode == "all_integers":
            assert 2 * numerator > denominator and upper < 2 * q
            terms = list(range(cutoff + 1, upper + 1))
            residue, details = block_product(modulus, cutoff + 1, upper, profile)
            assert residue == prod(terms) % modulus
            blocks = len(details["values"])
            for point, value in zip(details["points"], details["values"], strict=True):
                assert value == prod(point + j for j in range(1, details["width"] + 1)) % modulus
        else:
            assert 3 * numerator > denominator and upper < 3 * q
            residue, terms, blocks = odd_interval(modulus, cutoff, upper, profile)
        block_values += blocks
        assert gcd(modulus, residue) == 1
        regressions.append({"mode": mode, "N": modulus, "known_q": q, "known_p": p,
                            "c_numerator": numerator, "c_denominator": denominator,
                            "S": upper, "cutoff": cutoff, "terms": terms, "gcd": 1})

    elapsed = perf_counter_ns() - start
    assert len(odd_rows) == 120 and len(even_rows) == 16 and len(regressions) == 6
    counts = {
        "odd_prime_pair_certificates": len(odd_rows),
        "even_prime_pair_gcd_N_2_checks": len(even_rows),
        "all_integer_cutoff_counterexamples": 3,
        "odd_only_cutoff_counterexamples": 3,
        "individual_block_values_checked_including_regressions": block_values,
        "odd_terms_across_120_certificates": sum(row["odd_term_count"] for row in odd_rows),
        "upper_half_integer_terms_for_same_120_fixtures": sum(
            row["all_integer_upper_half_term_count"] for row in odd_rows),
    }
    results = {
        "author": "Dom the Developer", "status": "PASS", "maximum_N": 3127,
        "python_flint": flint.__version__, "counts": counts,
        "elapsed_ns_instrumented_supplement": elapsed,
        "phase_profile": {name: dict(sorted(values.items())) for name, values in sorted(profile.phases.items())},
        "scope": "Separate fixed toy supplement; original verification files and measurements are unchanged.",
        "limits": [
            "No arbitrary-number input, networking, key files, or challenge targets.",
            "Known factor labels are used only for fixture construction and expected answers.",
            "Stride-two products use actual monic product and remainder trees over word-size composite rings.",
            "All interval residues and individual block values are independently checked.",
            "Timings describe instrumented correctness work and are not asymptotic or speedup evidence.",
            "The six small counterexamples illustrate scoped sharpness; the universal sharpness statement relies on its proof and prime distribution."
        ],
        "odd_fixtures": odd_rows, "even_fixtures": even_rows,
        "cutoff_counterexamples": regressions,
    }
    output = Path(__file__).resolve().parent / "refinement_results.json"
    output.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "counts": counts,
                      "elapsed_seconds": elapsed / 1e9}, indent=2))


if __name__ == "__main__":
    main()
