#!/usr/bin/env python3
"""Fixed small arithmetic fixtures. Author: Dom the Developer.

Run without arguments. This is not an arbitrary-input factorization program.
"""

from __future__ import annotations

import csv
import json
import platform
import sys
from collections import defaultdict
from contextlib import contextmanager
from dataclasses import dataclass
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter_ns

try:
    import flint
    from flint import nmod_poly
except ImportError as exc:
    raise SystemExit("This fixed fixture harness requires python-flint==0.9.0.") from exc


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
OUTPUT = Path(__file__).resolve().parent


class Profile:
    def __init__(self):
        self.phases = defaultdict(lambda: defaultdict(int))

    @contextmanager
    def phase(self, name):
        start = perf_counter_ns()
        try:
            yield self.phases[name]
        finally:
            self.phases[name]["calls"] += 1
            self.phases[name]["elapsed_ns"] += perf_counter_ns() - start


@dataclass
class Node:
    polynomial: object
    left: Node | None = None
    right: Node | None = None


def product_tree(leaves, counters):
    """Balanced multiplication of monic input factors."""
    if len(leaves) == 1:
        return Node(leaves[0])
    middle = len(leaves) // 2
    left = product_tree(leaves[:middle], counters)
    right = product_tree(leaves[middle:], counters)
    counters["polynomial_multiplications"] += 1
    return Node(left.polynomial * right.polynomial, left, right)


def multipoint_values(polynomial, points, modulus, profile):
    """Monic product/remainder trees over Z/modulus Z.

    Point differences are never inverted. Composite moduli, nonunit
    differences, and repeated points are permitted.
    """
    if not points:
        return []
    with profile.phase("point_tree_build") as counters:
        tree = product_tree([nmod_poly([-x, 1], modulus) for x in points], counters)
    values = []
    with profile.phase("monic_remainder_evaluation") as counters:
        def descend(poly, node):
            assert int(node.polynomial[node.polynomial.degree()]) == 1
            counters["monic_remainders"] += 1
            remainder = poly % node.polynomial
            if node.left is None:
                values.append(int(remainder[0]) if len(remainder) else 0)
            else:
                descend(remainder, node.left)
                descend(remainder, node.right)
        descend(polynomial, tree)
    return values


def block_product(modulus, low, high, profile):
    """Product low..high modulo modulus using square-root-sized blocks.

    This routine receives no factor labels. All calls in this script are from
    the fixed tiny fixtures below; there is no arbitrary-N input surface.
    """
    length = max(0, high - low + 1)
    if not length:
        return 1, {"width": 0, "points": [], "values": [], "tail": 0}
    width = isqrt(length)
    width += width * width < length
    full_blocks, tail = divmod(length, width)
    with profile.phase("block_polynomial_build") as counters:
        leaves = [nmod_poly([j, 1], modulus) for j in range(1, width + 1)]
        polynomial = product_tree(leaves, counters).polynomial
    points = [low - 1 + j * width for j in range(full_blocks)]
    values = multipoint_values(polynomial, points, modulus, profile)
    with profile.phase("block_tail_aggregation") as counters:
        residue = 1
        for value in values:
            residue = residue * value % modulus
            counters["scalar_modular_multiplications"] += 1
        for value in range(low + full_blocks * width, high + 1):
            residue = residue * value % modulus
            counters["scalar_modular_multiplications"] += 1
    return residue, {"width": width, "points": points, "values": values, "tail": tail}


def direct_product(modulus, low, high, profile):
    with profile.phase("direct_interval_product") as counters:
        value = 1
        for d in range(low, high + 1):
            value = value * d % modulus
            counters["scalar_modular_multiplications"] += 1
    return value


def checked_gcd(modulus, residue, profile):
    with profile.phase("gcd") as counters:
        counters["gcd_operations"] += 1
        return gcd(modulus, residue)


def shorter_side_bit(modulus, threshold, profile):
    """A Boolean predicate under the distinct-semiprime promise.

    For the suffix, use the gcd VALUE g<=B, not the incorrect test g==1:
    a suffix can contain a multiple of q even if q<=B. Endpoints return
    constant bits under the promise and do not themselves recover factors.
    """
    upper = isqrt(modulus)
    assert 0 <= threshold <= upper
    if threshold == 0:
        return 0, 0, "zero"
    lower_length, upper_length = threshold - 1, upper - threshold
    if lower_length <= upper_length:
        if lower_length == 0:
            return 0, 0, "lower"
        residue, _ = block_product(modulus, 2, threshold, profile)
        return int(checked_gcd(modulus, residue, profile) > 1), lower_length, "lower"
    if upper_length == 0:
        return 1, 0, "upper"
    residue, _ = block_product(modulus, threshold + 1, upper, profile)
    return int(checked_gcd(modulus, residue, profile) <= threshold), upper_length, "upper"


def verify_block_values(modulus, details):
    for point, value in zip(details["points"], details["values"], strict=True):
        expected = prod(point + j for j in range(1, details["width"] + 1)) % modulus
        assert value == expected
    return len(details["values"])


def known_row_path(row):
    """Reference labels from a KNOWN row, not a factor-free oracle."""
    low, high = 2, 17
    bits, midpoints = [], []
    while low < high:
        middle = (low + high) // 2
        bit = int(row > middle)
        midpoints.append(middle)
        bits.append(bit)
        if bit:
            low = middle + 1
        else:
            high = middle
    assert low == row
    word = "".join(map(str, bits))
    assert len(word) == 4 and int(word, 2) == row - 2
    for j in range(3):
        assert midpoints[j + 1] - midpoints[j] == (2 * bits[j] - 1) * 2 ** (2 - j)
    assert row == midpoints[-1] + bits[-1]
    return {"row": row, "larger_prime": PRIMES[row - 1], "bits": word,
            "integer": int(word, 2), "midpoints": midpoints}


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Run without arguments: this harness has fixed toy fixtures only.")
    assert len(PRIMES) == 17 and all(
        all(p % d for d in range(2, isqrt(p) + 1)) for p in PRIMES)
    profile = Profile()
    counts = defaultdict(int)
    fixture_rows = []
    start = perf_counter_ns()
    for q, p in combinations(PRIMES, 2):
        modulus, upper = p * q, isqrt(p * q)
        assert modulus <= 3127 and q <= upper < p
        for threshold in range(upper + 1):
            with profile.phase("floor_difference_reference") as counters:
                detector = sum(modulus // d - (modulus - 1) // d
                               for d in range(2, threshold + 1))
                counters["integer_divisions"] += 2 * max(0, threshold - 1)
            expected = int(q <= threshold)  # Labels used ONLY for expected answers.
            assert detector == expected
            suffix_has_multiple = upper // q > threshold // q
            for low, high, expected_gcd in (
                (2, threshold, q if q <= threshold else 1),
                (threshold + 1, upper, q if suffix_has_multiple else 1),
            ):
                direct = direct_product(modulus, low, high, profile)
                blocked, details = block_product(modulus, low, high, profile)
                assert direct == blocked
                counts["individual_block_values_checked"] += verify_block_values(modulus, details)
                assert checked_gcd(modulus, blocked, profile) == expected_gcd
                counts["interval_product_and_gcd_checks"] += 1
            bit, selected_length, side = shorter_side_bit(modulus, threshold, profile)
            assert bit == expected
            if threshold >= 1:
                assert selected_length == min(threshold - 1, upper - threshold)
            else:
                assert selected_length == 0
            counts["selector_" + side] += 1
            counts["zero_length_selector_queries"] += selected_length == 0
            counts["threshold_checks"] += 1
        # A whole-factor certificate from the upper half, checked separately
        # from the constant endpoint Boolean of the threshold predicate.
        half_low = upper // 2 + 1
        half_residue, details = block_product(modulus, half_low, upper, profile)
        assert half_residue == direct_product(modulus, half_low, upper, profile)
        counts["individual_block_values_checked"] += verify_block_values(modulus, details)
        assert checked_gcd(modulus, half_residue, profile) == q
        counts["upper_half_factor_certificate_checks"] += 1
        counts["fixed_prime_pair_fixtures"] += 1
        counts["endpoint_boolean_checks"] += 3  # B=0, B=1, and B=S.
        fixture_rows.append({"N": modulus, "known_q": q, "known_p": p,
                             "S": upper, "thresholds_checked": upper + 1})

    # Two specific regressions: multiples in a suffix, and overtruncation.
    suffix_residue, _ = block_product(39, 5, 6, profile)
    suffix_gcd = checked_gcd(39, suffix_residue, profile)
    assert suffix_gcd == 3 and int(suffix_gcd == 1) == 0
    assert shorter_side_bit(39, 4, profile)[0] == 1
    third_residue, _ = block_product(95, 7, 9, profile)
    third_gcd = checked_gcd(95, third_residue, profile)
    assert third_gcd == 1
    counts["specific_regression_checks"] = 2

    # Repeated points and noninvertible point differences over composite rings.
    coefficients = [17, -3, 5, 0, 9, 1]
    stress_rows = []
    for modulus, points in (
        (6, [0, 2, 4, 3, 6, 2]),
        (91, [0, 7, 14, 13, 26, 7]),
        (143, [0, 11, 22, 13, 26, 11]),
        (3127, [0, 53, 106, 59, 118, 53]),
    ):
        polynomial = nmod_poly(coefficients, modulus)
        values = multipoint_values(polynomial, points, modulus, profile)
        expected = []
        for point in points:
            value = 0
            for coefficient in reversed(coefficients):
                value = (value * point + coefficient) % modulus
            expected.append(value)
        assert values == expected
        nonunit_pairs = sum(gcd(abs(a - b), modulus) > 1 for a, b in combinations(points, 2))
        assert nonunit_pairs > 0 and len(set(x % modulus for x in points)) < len(points)
        stress_rows.append({"modulus": modulus, "points": points, "values": values,
                            "nonunit_difference_pairs": nonunit_pairs})
        counts["composite_repeated_point_stress_fixtures"] += 1
        counts["stress_point_values_checked"] += len(points)

    transcripts = [known_row_path(row) for row in range(2, 18)]
    counts["transcript_rows_checked"] = len(transcripts)
    counts["transcript_bits_checked"] = 4 * len(transcripts)
    elapsed = perf_counter_ns() - start
    results = {
        "author": "Dom the Developer",
        "status": "PASS",
        "scope": "Fixed toy arithmetic fixtures only; no arbitrary input, network, keys, or challenge targets.",
        "python": platform.python_version(),
        "python_flint": flint.__version__,
        "polynomial_backend": "python-flint nmod_poly over word-size composite moduli",
        "primes": list(PRIMES),
        "maximum_N": max(row["N"] for row in fixture_rows),
        "counts": dict(sorted(counts.items())),
        "elapsed_ns_instrumented_verification": elapsed,
        "phase_profile": {name: dict(sorted(values.items())) for name, values in sorted(profile.phases.items())},
        "limits": [
            "Known prime labels generate fixtures and expected answers; the predicate reads only N and B.",
            "Reference transcripts use known target rows, not a factor-free HILO evaluator.",
            "At B=floor(sqrt(N)) the Boolean is 1 by the semiprime promise; that constant bit recovers no factor.",
            "Endpoint and upper-half factor-bearing gcd identities are verified separately from Boolean endpoint shortcuts.",
            "The suffix rule uses gcd<=B. Testing gcd==1 would be wrong because a suffix can contain multiples of an earlier q.",
            "Timings cover instrumented correctness with repeated computations, not scaling or speedup evidence.",
            "Theoretical fast polynomial multiplication bounds are not established by toy measurements.",
            "The nmod_poly backend is word-sized; this is not an arbitrary-precision factoring implementation."
        ],
        "regressions": {
            "suffix_contains_multiple": {"N": 39, "B": 4, "suffix": [5, 6], "gcd": suffix_gcd,
                                          "incorrect_gcd_equals_one_bit": 0, "correct_gcd_at_most_B_bit": 1},
            "top_third_does_not_cover_every_factor": {"N": 95, "S": 9, "interval": [7, 9], "gcd": third_gcd}
        },
        "fixtures": fixture_rows,
        "nonunit_and_repeated_point_stress": stress_rows,
        "transcripts": transcripts,
    }
    (OUTPUT / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    columns = ["phase", "calls", "elapsed_ns", "polynomial_multiplications", "monic_remainders",
               "scalar_modular_multiplications", "gcd_operations", "integer_divisions"]
    with (OUTPUT / "timing.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for name, values in sorted(profile.phases.items()):
            writer.writerow({"phase": name, **{key: values.get(key, 0) for key in columns[1:]}})
    print(json.dumps({"status": "PASS", "maximum_N": results["maximum_N"],
                      "counts": results["counts"], "elapsed_seconds": elapsed / 1e9}, indent=2))


if __name__ == "__main__":
    main()
