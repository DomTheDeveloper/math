"""Exact endpoint comparisons for four fixed, bounded interval diagnostics.

Dom the Developer. These checks validate finite numerical conclusions from
saved interval endpoints. They do not verify the interval backend or the
written uniform normalizer theorem, and accept no input arguments.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys


def ratio(pair):
    return F(*map(int, pair))


def endpoint(interval, side):
    return ratio(interval[side + "_ratio"])


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This fixed record checker accepts no arguments.")
    root = Path(__file__).resolve().parent
    source = root / "bounded_centered_profiles_results.json"
    record = json.loads(source.read_text())
    checks = {}

    def require(name, condition):
        if condition is not True:
            raise ArithmeticError(name)
        checks[name] = True

    require("exact_predeclared_inputs", record["predeclared_inputs"] == [15, 35, 77, 143])
    require("four_rows_only", [r["N"] for r in record["results"]] == [15, 35, 77, 143])
    require("largest_input_eight_bits", record["largest_bitlength"] == 8)
    require("no_large_modulus_trials", record["large_modulus_trials"] == 0)
    summaries = []
    for row in record["results"]:
        n = row["N"]
        prefix = f"N{n}_"
        require(prefix + "enclosed", row["status"] == "enclosed")
        require(prefix + "prescribed_B", row["B"] == 20 * n * (n.bit_length() + 2))
        lo = endpoint(row["S0"], "lower")
        hi = endpoint(row["S0"], "upper")
        root_lower = endpoint(row["root"], "lower")
        root_upper = endpoint(row["root"], "upper")
        require(prefix + "sum_width_budget", 0 <= hi - lo <= F(1, 64) / root_upper)
        require(prefix + "distance_radius_budget", 0 <= ratio(row["Q_radius_ratio"]) < F(1, 16))
        groups = row["final_partition_profile"]
        pos = groups["strictly_positive_energy_lower_bound"]
        zero = groups["energy_range_retains_zero"]
        require(prefix + "one_zero_retaining_panel", zero["panels"] == 1)
        require(prefix + "zero_retaining_width_under_one_over_100_sqrtB",
                endpoint(zero["sqrt_B_times_total_x_width"], "upper") < F(1, 100))
        require(prefix + "panel_count_accounting", pos["panels"] + zero["panels"] == row["final_panels"])
        require(prefix + "parameter_width_accounting",
                ratio(pos["fraction_of_parameter_domain_exact"])
                + ratio(zero["fraction_of_parameter_domain_exact"]) == 1)

        # D = sqrt(pi*B)*Z lies strictly between these values by the
        # published uniform theorem. This written theorem is an input.
        d_lower = 1 - F(1, 1000 * row["B"])
        d_upper = 1 + F(501, 1000 * row["B"])
        pos_mass_lower = endpoint(pos["normalized_mass_contribution"], "lower")
        zero_mass_upper = endpoint(zero["normalized_mass_contribution"], "upper")
        require(prefix + "positive_region_has_over_96_percent_of_mass",
                pos_mass_lower > F(24, 25) * d_upper)
        require(prefix + "zero_panel_has_under_2_point_5_percent_of_mass",
                zero_mass_upper < F(1, 40) * d_lower)

        # Removing every positive-energy panel changes S0 by M*Y_pos.
        # Relative to its allowed 1/(128*sqrt(N)) tolerance, the following
        # is a rigorously outward lower bound, conditional on the intervals.
        omitted_sum_lower = endpoint(pos["normalized_centered_contribution"], "lower")
        tolerance_ratio_lower = omitted_sum_lower * 128 * root_lower
        require(prefix + "positive_region_omission_exceeds_100_sum_tolerances",
                tolerance_ratio_lower > 100)
        summaries.append({
            "N": n,
            "final_panels": row["final_panels"],
            "zero_retaining_panels": zero["panels"],
            "positive_energy_region_mass_fraction_lower": [str((pos_mass_lower / d_upper).numerator), str((pos_mass_lower / d_upper).denominator)],
            "zero_retaining_region_mass_fraction_upper": [str((zero_mass_upper / d_lower).numerator), str((zero_mass_upper / d_lower).denominator)],
            "omitted_sum_error_in_tolerance_units_lower": [str(tolerance_ratio_lower.numerator), str(tolerance_ratio_lower.denominator)],
        })
    result = {
        "status": "PASS",
        "author": "Dom the Developer",
        "exact_checks": checks,
        "exact_check_count": len(checks),
        "source_record_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "fixed_inputs": [15, 35, 77, 143],
        "arithmetic": "Python integer and Fraction comparisons only; no floating-point comparisons.",
        "summaries": summaries,
        "scope": "Finite endpoint checks only; experimental mpmath.iv enclosures and the written normalizer theorem remain trusted inputs.",
        "conclusion": "Positive energy does not justify zero contribution: even with one zero-retaining panel, the remaining panels carry over 96% of mass and omitting them exceeds 100 allowed sum-error units in all four fixed examples.",
        "large_modulus_trials": 0,
        "formal_verification": False,
    }
    (root / "profile_exact_checks_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "exact_checks": len(checks),
                      "fixed_inputs": result["fixed_inputs"]}))


if __name__ == "__main__":
    main()
