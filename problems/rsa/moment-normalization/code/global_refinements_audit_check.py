"""Fixed exact constants for an independent review of three moment theorems.

Dom the Developer. No modulus, integration or factor input is accepted.
The complete geometric and analytic arguments remain written proof inputs.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This fixed audit accepts no arguments.")
    checks = {
        "A_first_constant": 400*F(22, 7)**2 < 9*F(307, 40)**3,
        "A_second_constant": 544**2*F(22, 7) < 5*F(307, 40)**6,
        "core_threshold_outside_gap": F(307, 40)/16 > F(3, 4*15),
        "G_prefactor_below_one": 3*7 > 16,
        "G_exponent_above_one_third": F(7, 16) > F(1, 3),
        "G_series_coefficient": F(162, 120) == F(27, 20),
        "G_minimum_B_comparison": F(27, 20*1800) == F(3, 4000) < F(1, 1000),
        "T_minimum_b_exponent": -22-F(21, 2)*4 == -64,
        "T_power_below_one_thousandth": F(1, 2**64) < F(1, 1000),
        "C_a_lower": F(307, 40) > F(15, 2),
        "C_cubic_constant": 680**2 < 5*3**5*F(307, 40)**3,
        "C_core_budget": F(1, 30)+F(1, 400) == F(43, 1200),
        "C_outer_budget": 2*(F(17, 8)-2)/1000 == F(1, 4000),
        "C_total_budget": F(43, 1200)+F(1, 4000) == F(433, 12000),
        "C_margin": F(1, 25)-F(433, 12000) == F(47, 12000) > 0,
        "C_Q_constant": 2*(F(17, 8)-1)/25 == F(9, 100),
        "C_2048_denominator": 100*20*(2048+2) == 4100000,
    }
    if not all(checks.values()):
        raise ArithmeticError([k for k, value in checks.items() if not value])
    record = {
        "status": "PASS",
        "author": "Dom the Developer",
        "audited_source": "global-moment-refinements.md",
        "audited_source_sha256": "18a4c0ef8dfe8634bb7e4ca13fb57d9de77f8cd5ff2da34714e6170bac8798b9",
        "arithmetic": "Exact Python integer and Fraction arithmetic.",
        "checks": checks,
        "check_count": len(checks),
        "written_review": {
            "theorem_A": "PASS",
            "theorem_B": "PASS",
            "theorem_C": "PASS",
            "monotonicity_and_core_existence": "PASS",
            "normalizer_maximum_vs_centered_error_sum": "PASS",
            "minimum_N_and_B_tails": "PASS",
            "paired_branch_difference": "PASS",
            "no_hidden_inverse_branch_algorithm_claim": "PASS",
        },
        "cost_theorem_scope": "Original analytic centered integrand only; no automatic transfer to the Jacobian weight.",
        "moduli_constructed_or_tested": 0,
        "integral_evaluations": 0,
        "factor_search_performed": False,
        "Jacobian_implementation_supplied": False,
        "formal_verification": False,
        "timing_or_scaling_measurement": False,
    }
    Path(__file__).with_name("global_refinements_audit_results.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "exact_check_count": len(checks),
                      "moduli_constructed_or_tested": 0}, indent=2))


if __name__ == "__main__":
    main()
