#!/usr/bin/env python3
"""Reproduce the fixed small-input checks for Semiprime Coordinates.

This is an evidence generator for 300 known prime pairs and four fixed optical
illustrations. It has no arbitrary-input factoring interface. Exact arithmetic
checks and floating-point illustrations are reported separately.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
    43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)
MAX_PRODUCT = 97 * 89
PI_LIMIT = MAX_PRODUCT // 2


def require(condition: bool, message: str) -> None:
    """Keep checks active even when Python is run with optimization enabled."""
    if not condition:
        raise AssertionError(message)


def prime_count_table() -> list[int]:
    sieve = [True] * (PI_LIMIT + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, math.isqrt(PI_LIMIT) + 1):
        if sieve[p]:
            for k in range(p * p, PI_LIMIT + 1, p):
                sieve[k] = False
    require(tuple(i for i in range(98) if sieve[i]) == PRIMES,
            "The fixed cohort must contain exactly the first 25 primes.")
    counts = []
    count = 0
    for flag in sieve:
        count += int(flag)
        counts.append(count)
    return counts


def triangle(k: int) -> int:
    return k * (k + 1) // 2


def triangular_row(index: int) -> int:
    """Return r with T_(r-1) < index <= T_r, using integer arithmetic."""
    require(index >= 1, "Indices start at one.")
    return (1 + math.isqrt(8 * index - 7)) // 2


def coordinate_rows() -> tuple[list[dict[str, int]], dict]:
    pi = prime_count_table()
    rows = []
    tested_summands = 0
    for a, p in enumerate(PRIMES, 1):
        for b, q in enumerate(PRIMES[:a - 1], 1):
            n = p * q
            limit = math.isqrt(n)
            selected_q = selected_i = selected_j = selected_count = 0
            for d in range(2, limit + 1):
                delta = n // d - (n - 1) // d
                require(delta in (0, 1) and delta == int(n % d == 0),
                        f"Divisor indicator failed for N={n}, d={d}.")
                selected_q += d * delta
                selected_i += delta * (triangle(pi[n // d] - 2) + pi[d])
                selected_j += delta * (triangle(n // d - 3) + d - 1)
                selected_count += delta
                tested_summands += 1
            expected_i = triangle(a - 2) + b
            expected_j = triangle(p - 3) + q - 1
            i_row = triangular_row(selected_i)
            decoded_a = i_row + 1
            decoded_b = selected_i - triangle(i_row - 1)
            j_row = triangular_row(selected_j)
            decoded_p = j_row + 2
            decoded_q = selected_j - triangle(j_row - 1) + 1
            require(selected_count == 1 and selected_q == q,
                    f"Unique divisor selection failed for N={n}.")
            require(selected_i == expected_i and (decoded_a, decoded_b) == (a, b),
                    f"Prime-rank coordinate check failed for N={n}.")
            require(selected_j == expected_j and (decoded_p, decoded_q) == (p, q),
                    f"Integer-pair coordinate check failed for N={n}.")
            require(decoded_p * decoded_q == n, f"Product verification failed for N={n}.")
            require(8 * selected_j < n * n, f"Coordinate size bound failed for N={n}.")
            rows.append({
                "N": n, "p": p, "q": q, "bit_length": n.bit_length(),
                "larger_prime_rank": a, "smaller_prime_rank": b,
                "literal_divisor_terms": limit - 1, "q_from_N": selected_q,
                "i_expected": expected_i, "i_from_N": selected_i,
                "decoded_larger_rank": decoded_a, "decoded_smaller_rank": decoded_b,
                "J_expected": expected_j, "J_from_N": selected_j,
                "decoded_p": decoded_p, "decoded_q": decoded_q,
            })
    require(len(rows) == 300 and tested_summands == 10300, "Cohort totals changed.")
    require(len({row["N"] for row in rows}) == 300, "Products must be distinct.")
    require([row["i_from_N"] for row in rows] == list(range(1, 301)),
            "The original plotting indices must enumerate the fixed prime rows.")
    sample = next(row for row in rows if row["N"] == 221)
    require((sample["i_from_N"], sample["J_from_N"]) == (21, 117),
            "The N=221 worked example changed.")
    summary = {
        "schema_version": 1,
        "evidence_kind": "exact integer arithmetic on a fixed known-factor cohort",
        "cohort": {"first_primes": list(PRIMES), "distinct_pairs": len(rows),
                   "minimum_N": min(row["N"] for row in rows), "maximum_N": MAX_PRODUCT,
                   "minimum_bit_length": min(row["bit_length"] for row in rows),
                   "maximum_bit_length": max(row["bit_length"] for row in rows)},
        "checks": {"divisor_indicator_terms": tested_summands,
                   "unique_smaller_factor_selectors": len(rows),
                   "original_index_formulas": len(rows), "prime_rank_decoders": len(rows),
                   "integer_pair_coordinate_formulas": len(rows),
                   "integer_pair_decoders": len(rows), "decoded_product_checks": len(rows),
                   "J_less_than_N_squared_over_8": len(rows)},
        "resources": {"literal_divisor_terms_total": tested_summands,
                      "maximum_literal_divisor_terms_per_input": max(row["literal_divisor_terms"] for row in rows),
                      "prime_count_table_maximum_argument": PI_LIMIT,
                      "prime_count_table_entries": PI_LIMIT + 1,
                      "time_and_memory_benchmark": "not performed"},
        "worked_example_N221": sample,
        "scope": {"inputs_generated_from_known_small_primes": True,
                  "unknown_2048_bit_recovery_performed": False,
                  "polynomial_time_evaluator_established": False,
                  "formal_kernel_check_claimed": False},
    }
    return rows, summary


def decimal_observation(value: float) -> str:
    return format(value, ".12f")


def optical_observation(n: int, d: int, paths: int, exponent: int) -> dict:
    # Reduce phases with integers before calling libm. The resulting trigonometric
    # values are still floating-point illustrations, not certified intervals.
    residues = [(pow(m, exponent, d) * (n % d)) % d for m in range(paths)]
    real = math.fsum(math.cos(math.tau * r / d) for r in residues) / paths
    imag = math.fsum(math.sin(math.tau * r / d) for r in residues) / paths
    intensity = real * real + imag * imag
    require(-1e-12 <= intensity <= 1 + 1e-12, "Intensity outside its expected range.")
    return {"N": n, "candidate_d": d, "paths_M": paths, "exponent_j": exponent,
            "phase_residue_numerators": residues, "phase_denominator": d,
            "is_exact_divisor": n % d == 0, "intensity": decimal_observation(intensity),
            "largest_path_offset_in_units_of_base_x": (paths - 1) ** exponent}


def physics_observations() -> dict:
    n = 221
    x = math.sqrt(n)
    energy = math.sin(math.pi * x) ** 2 + math.sin(math.pi * n / x) ** 2
    curvature = 4 * math.pi ** 2 * math.cos(math.tau * x) + 2 * math.pi / x * math.sin(math.tau * x)
    force = -math.pi * math.sin(math.tau * x) + math.pi * n / x ** 2 * math.sin(math.tau * n / x)
    # Exact rational bracket used by the written positivity proof.
    require(89 * 89 < 36 * n and n < 15 * 15, "The rational square-root bracket failed.")
    require(energy > 0 and curvature > 0 and abs(force) < 1e-10,
            "The fixed floating illustration does not agree with the analytic example.")
    optical = [optical_observation(11111, d, paths, exponent)
               for paths, exponent in [(4, 2), (4, 3), (8, 3)] for d in (41, 101)]
    require(all(float(row["intensity"]) == 1.0 for row in optical if row["candidate_d"] == 41),
            "The exact-divisor phase example changed.")
    resonance = optical_observation(26671, 127, 3, 7)
    closed_form = 1 - 8 / 9 * math.sin(math.pi / 127) ** 2
    require(abs(float(resonance["intensity"]) - closed_form) < 1e-11,
            "The fixed high-power resonance identity disagrees numerically.")
    return {
        "schema_version": 1,
        "evidence_kind": "fixed floating-point illustrations with exact integer phase residues",
        "numeric_method": "Python binary64 math functions; observations rounded to 12 decimal places",
        "rigorous_interval_certification": False,
        "potential_N221": {"dimensionless_coordinate": decimal_observation(x),
                           "energy_at_sqrt_N": decimal_observation(energy),
                           "curvature_at_sqrt_N": decimal_observation(curvature),
                           "floating_force_residual": decimal_observation(force),
                           "true_zero_coordinates": [13, 17],
                           "exact_rational_bracket": "89/6 < sqrt(221) < 15",
                           "analytic_stationarity_and_positive_curvature": "proved in the manuscript"},
        "optical_N11111": optical,
        "high_power_resonance": {**resonance, "closed_form_intensity": "1 - (8/9) sin^2(pi/127)"},
        "scope": {"hardware_constructed": False, "factor_recovery_benchmark": False,
                  "unknown_2048_bit_recovery_performed": False},
    }


def csv_text(rows: list[dict[str, int]]) -> str:
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def verify_saved_observations(actual, expected, path="root") -> None:
    if isinstance(expected, dict):
        require(isinstance(actual, dict) and actual.keys() == expected.keys(), f"Fields differ at {path}.")
        for key in expected:
            verify_saved_observations(actual[key], expected[key], f"{path}.{key}")
    elif isinstance(expected, list):
        require(isinstance(actual, list) and len(actual) == len(expected), f"List length differs at {path}.")
        for i, (left, right) in enumerate(zip(actual, expected)):
            verify_saved_observations(left, right, f"{path}[{i}]")
    elif isinstance(expected, str) and expected.count(".") == 1 and expected.replace("-", "", 1).replace(".", "", 1).isdigit():
        require(isinstance(actual, str) and math.isclose(float(actual), float(expected), rel_tol=0, abs_tol=1e-10),
                f"Floating illustration differs at {path}.")
    else:
        require(actual == expected, f"Value differs at {path}.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="regenerate the three fixed evidence files")
    mode.add_argument("--check", action="store_true", help="check the packaged evidence (default)")
    args = parser.parse_args()
    rows, exact = coordinate_rows()
    observations = physics_observations()
    rendered_csv = csv_text(rows)
    if args.write:
        DATA.mkdir(parents=True, exist_ok=True)
        (DATA / "coordinate-checks.csv").write_text(rendered_csv, encoding="utf-8")
        (DATA / "exact-checks.json").write_text(json.dumps(exact, indent=2) + "\n", encoding="utf-8")
        (DATA / "physics-observations.json").write_text(json.dumps(observations, indent=2) + "\n", encoding="utf-8")
    else:
        require((DATA / "coordinate-checks.csv").read_text(encoding="utf-8") == rendered_csv,
                "Packaged coordinate CSV does not match its fixed-cohort regeneration.")
        require(json.loads((DATA / "exact-checks.json").read_text(encoding="utf-8")) == exact,
                "Packaged exact JSON does not match regeneration.")
        verify_saved_observations(json.loads((DATA / "physics-observations.json").read_text(encoding="utf-8")), observations)
    print(json.dumps({"status": "written" if args.write else "passed",
                      "fixed_pairs": len(rows), "divisor_terms": exact["checks"]["divisor_indicator_terms"],
                      "largest_N": MAX_PRODUCT, "largest_bit_length": MAX_PRODUCT.bit_length(),
                      "unknown_2048_bit_recovery_performed": False}, indent=2))


if __name__ == "__main__":
    main()
