"""Exact small-constant checks for the 2048-bit accuracy corollary.

Dom the Developer. This program has no modulus or factor input. It performs
no integration, primality test, factor search, or large-modulus experiment.
Its output is deterministic; it supplements the written specialization proof.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This fixed constant checker accepts no arguments.")
    checks = {}

    def require(name, condition):
        if condition is not True:
            raise ArithmeticError(name)
        checks[name] = True

    B_multiplier = 20 * (2048 + 2)
    normalizer_multiplier = 1000 * B_multiplier
    require("B_multiplier", B_multiplier == 41000)
    require("normalizer_denominator_multiplier", normalizer_multiplier == 41000000)
    c_upper = F(212133, 100000)
    require("positive_c_upper_squared", c_upper > 0 and c_upper * c_upper > F(9, 2))
    root_lower = F(5062, 25)
    require("positive_root_lower_squared", root_lower > 0 and root_lower * root_lower < B_multiplier)
    analytic_upper = (c_upper - 1) / (4 * root_lower)
    require("analytic_majorant_identity", analytic_upper == F(112133, 80992000))
    analytic_target = F(277, 200000)
    require("analytic_majorant_below_target", analytic_upper < analytic_target)
    require("analytic_comparison_margin", analytic_target - analytic_upper == F(1023, 2024800000))
    coarse_c_upper = F(17, 8)
    require("positive_coarse_c_upper_squared", coarse_c_upper > 0 and coarse_c_upper * coarse_c_upper > F(9, 2))
    require("sum_error_propagation_coefficient", F(2, 128) == F(1, 64))
    numerical_upper = analytic_target + (coarse_c_upper - 1) / 64 + F(1, 128)
    require("conditional_numerical_majorant_identity", numerical_upper == F(42841, 1600000))
    numerical_target = F(27, 1000)
    require("conditional_numerical_majorant_below_target", numerical_upper < numerical_target)
    require("conditional_numerical_comparison_margin", numerical_target - numerical_upper == F(359, 1600000))
    require("conditional_target_below_one_over_32", numerical_target < F(1, 32))

    def ratio(value):
        return {"numerator": str(value.numerator), "denominator": str(value.denominator)}

    result = {
        "status": "PASS",
        "author": "Dom the Developer",
        "scope": "Small exact constants for a mathematical 2048-bit specialization only.",
        "arithmetic": "Python integer and Fraction arithmetic; no floating-point arithmetic.",
        "assumptions": [
            "N is stipulated to have bit length 2048.",
            "N=pq for two distinct 1024-bit primes p>q.",
            "The published uniform normalizer and first-moment theorems apply once p<2q is proved.",
        ],
        "bit_length_balance_proof": "2^1023 <= q < p < 2^1024 = 2*2^1023 <= 2q.",
        "B_over_N": B_multiplier,
        "one_thousand_B_over_N": normalizer_multiplier,
        "exact_checks": checks,
        "exact_check_count": len(checks),
        "c_upper": ratio(c_upper),
        "sqrt_41000_lower": ratio(root_lower),
        "analytic_error_rational_majorant": ratio(analytic_upper),
        "analytic_error_published_target": ratio(analytic_target),
        "conditional_numerical_error_majorant": ratio(numerical_upper),
        "conditional_numerical_error_published_target": ratio(numerical_target),
        "conditional_numerical_hypotheses": [
            "Certified absolute error at most 1/(128*sqrt(N)) in S0.",
            "Certified final error at most 1/128 relative to the exact projected quadratic applied to that approximate S0.",
        ],
        "moduli_constructed_or_tested": 0,
        "integral_evaluations": 0,
        "factor_search_performed": False,
        "large_modulus_trials": 0,
        "efficient_evaluator_proved": False,
        "formal_verification": False,
        "deterministic_record": True,
        "cost_scope": "Thirteen fixed small rational checks; no performance or scaling measurement.",
    }
    destination = Path(__file__).with_name("bit2048_constants_results.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"],
                      "exact_check_count": len(checks),
                      "analytic_target": "277/200000 = 0.001385",
                      "conditional_numerical_target": "27/1000 = 0.027",
                      "moduli_constructed_or_tested": 0}, indent=2))


if __name__ == "__main__":
    main()
