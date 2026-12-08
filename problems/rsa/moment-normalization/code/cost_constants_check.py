"""Fixed rational comparisons used in a restricted integration cost proof.

Dom the Developer. No modulus, factor, integration or target input is accepted.
The written model hypotheses and real/complex analysis remain proof inputs.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This fixed constant check accepts no arguments.")
    checks = {}

    def require(name, condition):
        if condition is not True:
            raise ArithmeticError(name)
        checks[name] = True

    require("left_band_amplitude", F(3, 4) + F(4, 3) - 2 == F(1, 12))
    require("c_upper_squared", F(17, 8) ** 2 > F(9, 2))
    require("sqrt5_upper_squared", F(8, 3) ** 2 > 5)
    require("global_amplitude_majorant", (F(17, 8) - 2) * F(8, 3) == F(1, 3))
    require("inverse_sqrt2_upper_squared", F(71, 100) ** 2 > F(1, 2))
    require("left_band_width_majorant", F(3, 4) - F(71, 100) == F(1, 25))
    require("minimum_parameter_above_upper_target_threshold", 20 * 15 * (4 + 2) > 12 ** 2)
    require("complex_exponential_majorant", F(680, 4096) < F(1, 6))
    require("normalized_complex_amplitude_majorant", 6 * 5 * 2 == 60)
    require("retained_panel_multiplier", 2 * 64 == 128)
    require("combined_truncation_aliasing_majorant", F(4, 3) + F(8, 3) == 4)
    require("bit2048_model_count_comparison", 2 * 1023 < 2047 and 25 < 32 and 1023 - 5 == 1018)

    result = {
        "status": "PASS",
        "author": "Dom the Developer",
        "scope": "Fixed constants for a restricted integration model and a conditional cover theorem.",
        "arithmetic": "Exact Python integer and Fraction arithmetic.",
        "checks": checks,
        "check_count": len(checks),
        "moduli_constructed_or_tested": 0,
        "integral_evaluations": 0,
        "factor_search_performed": False,
        "universal_factoring_lower_bound_claimed": False,
        "efficient_cover_constructed": False,
        "formal_verification": False,
        "timing_or_scaling_measurement": False,
    }
    Path(__file__).with_name("cost_constants_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "check_count": len(checks),
                      "moduli_constructed_or_tested": 0}, indent=2))


if __name__ == "__main__":
    main()
