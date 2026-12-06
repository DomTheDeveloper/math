#!/usr/bin/env python3
"""Exact, fixed finite checks of normalized Fourier-filter extremizers.

By Dom the Developer, December 6, 2026.

Only standard-library Fraction arithmetic is used for mathematical checks.
The fixed parameter j specifies t = 2**(-j); it is not an RSA bit length.
There is no target input, zeta evaluation, factor routine, or network access.
Continuous optimality and variance inequalities have written proofs in README;
the program checks their specified finite rational witnesses, not those proofs.
"""

import argparse
from datetime import datetime, timezone
from fractions import Fraction
import json
from pathlib import Path
import platform
import sys
import time

try:
    import resource
except ImportError:
    resource = None


EXPONENTS = (1, 2, 4, 8, 16, 32, 64, 128, 512, 1024, 4096, 8192)
QZERO = Fraction(0)
QONE = Fraction(1)
QHALF = Fraction(1, 2)
CZERO = (QZERO, QZERO)
CONE = (QONE, QZERO)
CI = (QZERO, QONE)


def cadd(left, right):
    return (left[0] + right[0], left[1] + right[1])


def cscale(value, scalar):
    return (value[0] * scalar, value[1] * scalar)


def cmul(left, right):
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def cconj(value):
    return (value[0], -value[1])


def cnorm_squared(value):
    return value[0] * value[0] + value[1] * value[1]


def csum(values):
    total = CZERO
    for value in values:
        total = cadd(total, value)
    return total


def moment(weights, phases):
    return csum(cmul(weight, phase) for weight, phase in zip(weights, phases))


class Checks:
    def __init__(self, label):
        self.label = label
        self.names = []

    def require(self, condition, name):
        if not condition:
            raise AssertionError(f"{self.label}: {name}")
        self.names.append(name)

    def result(self):
        return {
            "passed": True,
            "check_count": len(self.names),
            "checks": self.names,
        }


def positive_boundary():
    """The epsilon=0 sharp positive example has endpoint phases +i and -i."""
    checks = Checks("positive boundary")
    weights = ((QHALF, QZERO), (QHALF, QZERO))
    phases = (CI, cconj(CI))
    checks.require(csum(weights) == CONE, "mass_one")
    checks.require(moment(weights, phases) == CZERO, "zero_forward_moment")
    checks.require(
        moment(weights, tuple(cconj(z) for z in phases)) == CZERO,
        "zero_backward_moment",
    )
    checks.require(sum(weight[0] for weight in weights) == QONE, "variation_one")
    checks.require(moment(weights, (CONE, CONE)) == CONE, "unit_error_attains_norm")
    result = checks.result()
    result["interpretation"] = (
        "Positive probability weights at phases +/-i: alpha=pi/2, epsilon=0. "
        "Phase identities are exact; the continuous bandwidth theorem is a "
        "written proof in README."
    )
    return result


def check_exponent(j):
    started = time.perf_counter()
    checks = Checks(f"j={j}")
    t = Fraction(1, 1 << j)
    c = (1 - t * t) / (1 + t * t)
    s = 2 * t / (1 + t * t)
    phase_plus = (c, s)
    phase_minus = (c, -s)
    checks.require(QZERO < t < QONE, "half_angle_parameter_in_range")
    checks.require(QZERO < c < QONE and QZERO < s < QONE, "first_quadrant_phase")
    checks.require(c * c + s * s == QONE, "rational_unit_circle")
    checks.require((1 - c) / s == t, "half_angle_identity")
    checks.require(cmul(phase_plus, phase_minus) == CONE, "conjugate_phases")

    positive_weights = ((QHALF, QZERO), (QHALF, QZERO))
    positive_phases = (phase_plus, phase_minus)
    positive_response = moment(positive_weights, positive_phases)
    checks.require(csum(positive_weights) == CONE, "positive_mass_one")
    checks.require(positive_response == (c, QZERO), "positive_response_equals_c")
    checks.require(positive_response != CZERO, "positive_small_arc_response_nonzero")
    centered_first_moment = csum(
        (
            cscale(phase_plus, QHALF),
            cscale(phase_minus, -QHALF),
        )
    )
    derivative = cmul(CI, centered_first_moment)
    checks.require(derivative == (-s, QZERO), "positive_derivative_moment")
    checks.require(
        cnorm_squared(derivative) == 1 - cnorm_squared(positive_response),
        "variance_covariance_bound_equality",
    )

    # Real signed extremizer: positive endpoints, negative center.
    real_endpoint = Fraction(1, 2) / (1 - c)
    real_center = -c / (1 - c)
    real_weights = (
        (real_endpoint, QZERO),
        (real_center, QZERO),
        (real_endpoint, QZERO),
    )
    real_phases = (phase_plus, CONE, phase_minus)
    real_variation = sum(abs(weight[0]) for weight in real_weights)
    real_dual_constant = (1 + c) / (1 - c)
    real_dual_cosine = -2 / (1 - c)
    real_dual_values = tuple(
        (real_dual_constant + real_dual_cosine * phase[0], QZERO)
        for phase in real_phases
    )
    real_noise = ((QONE, QZERO), (-QONE, QZERO), (QONE, QZERO))
    checks.require(real_endpoint > 0 and real_center < 0, "real_weight_signs")
    checks.require(csum(real_weights) == CONE, "real_mass_one")
    checks.require(moment(real_weights, real_phases) == CZERO, "real_forward_moment_zero")
    checks.require(
        moment(real_weights, tuple(cconj(z) for z in real_phases)) == CZERO,
        "real_backward_moment_zero",
    )
    checks.require(real_variation == 1 / (t * t), "real_variation_half_angle_formula")
    checks.require(real_variation == Fraction(1 << (2 * j)), "real_variation_power_formula")
    checks.require(real_variation == real_dual_constant, "real_primal_dual_value_equality")
    checks.require(real_dual_values == real_noise, "real_dual_support_values")
    checks.require(
        all(cnorm_squared(value) == 1 for value in real_dual_values),
        "real_dual_support_moduli_one",
    )
    checks.require(
        moment(real_weights, real_dual_values) == (real_variation, QZERO),
        "real_dual_integral_attains_variation",
    )
    checks.require(
        moment(real_weights, real_noise) == (real_variation, QZERO),
        "real_unit_perturbation_attains_variation",
    )
    noise_level = Fraction(1, 8)
    checks.require(
        moment(real_weights, tuple(cscale(e, noise_level) for e in real_noise))
        == (noise_level * real_variation, QZERO),
        "real_scaled_perturbation_attains_variation",
    )

    # Complex extremizer: conjugate endpoint weights, with known rational norms.
    complex_plus = (QHALF, c / (2 * s))
    complex_minus = cconj(complex_plus)
    complex_weights = (complex_plus, complex_minus)
    complex_phases = (phase_plus, phase_minus)
    complex_variation = 1 / s
    endpoint_norm = complex_variation / 2
    checks.require(csum(complex_weights) == CONE, "complex_mass_one")
    checks.require(
        moment(complex_weights, complex_phases) == CZERO,
        "complex_forward_moment_zero",
    )
    checks.require(
        moment(complex_weights, tuple(cconj(z) for z in complex_phases)) == (2 * c, QZERO),
        "complex_backward_moment_equals_2c",
    )
    checks.require(2 * c > 0, "complex_single_notch_is_not_two_sided")
    checks.require(
        all(cnorm_squared(weight) == endpoint_norm * endpoint_norm for weight in complex_weights),
        "complex_exact_endpoint_norm_squares",
    )
    checks.require(endpoint_norm > 0, "complex_positive_norm_roots")
    checks.require(2 * endpoint_norm == complex_variation, "complex_variation_from_atom_norms")
    checks.require(
        complex_variation == Fraction((1 << (2 * j)) + 1, 1 << (j + 1)),
        "complex_variation_power_formula",
    )
    complex_dual_values = tuple(
        cscale(cadd(CONE, cscale(phase, -c)), 1 / s)
        for phase in complex_phases
    )
    complex_noise = tuple(cscale(cconj(weight), 1 / endpoint_norm) for weight in complex_weights)
    checks.require(complex_dual_values == ((s, -c), (s, c)), "complex_dual_support_values")
    checks.require(
        all(cnorm_squared(value) == 1 for value in complex_dual_values),
        "complex_dual_support_moduli_one",
    )
    checks.require(
        moment(complex_weights, complex_dual_values) == (complex_variation, QZERO),
        "complex_primal_dual_value_equality",
    )
    checks.require(complex_noise == complex_dual_values, "complex_polar_perturbation_equals_dual")
    checks.require(
        moment(complex_weights, complex_noise) == (complex_variation, QZERO),
        "complex_unit_perturbation_attains_variation",
    )
    checks.require(
        moment(complex_weights, tuple(cscale(e, noise_level) for e in complex_noise))
        == (noise_level * complex_variation, QZERO),
        "complex_scaled_perturbation_attains_variation",
    )
    checks.require((1 - c) / s <= 1, "complex_dual_center_within_unit_disk")
    checks.require(real_variation >= complex_variation >= 1, "norm_ordering_and_normalization")
    checks.require(
        Fraction(1 << (j - 1)) < complex_variation < Fraction(1 << j),
        "complex_log2_norm_between_j_minus_one_and_j",
    )
    checks.require(
        complex_variation * complex_variation * ((1 - c) ** 2 + s * s) >= 1,
        "complex_chord_bound",
    )
    checks.require(
        real_variation * real_variation * ((1 - c) ** 2 + s * s) >= 1,
        "real_chord_bound",
    )

    # The dual norm statements over the entire phase arc are proved in README.
    # These finite tests verify endpoint values, objectives, and matching primal
    # witnesses exactly; they do not replace that continuous proof.
    fractions = [
        t, c, s, real_endpoint, real_center, real_variation,
        real_dual_constant, real_dual_cosine, complex_variation, endpoint_norm,
    ]
    for values in (real_weights, complex_weights, real_dual_values, complex_dual_values):
        fractions.extend(component for value in values for component in value)
    result = checks.result()
    result.update(
        {
            "j": j,
            "epsilon": 0,
            "symbolic_values": {
                "t": f"2^(-{j})",
                "c": f"(2^{2*j}-1)/(2^{2*j}+1)",
                "s": f"2^{j+1}/(2^{2*j}+1)",
                "alpha": f"2*arctan(2^(-{j}))",
                "W_complex": f"(2^{2*j}+1)/2^{j+1}",
                "W_real": f"2^{2*j}",
                "complex_backward_response": "2*c",
            },
            "absolute_error_precision_overhead": {
                "real_log2_W_exact": 2 * j,
                "complex_log2_W_strict_interval": [j - 1, j],
                "complex_ceiling_log2_W_exact": j,
                "qualification": "Norm-only overhead, not an end-to-end complexity estimate.",
            },
            "phase_denominator_bit_length": c.denominator.bit_length(),
            "largest_recorded_fraction_component_bits": max(
                max(abs(value.numerator).bit_length(), value.denominator.bit_length())
                for value in fractions
            ),
            "wall_seconds": time.perf_counter() - started,
        }
    )
    return result


def peak_rss_bytes():
    if resource is None:
        return None
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform == "darwin":
        return int(value)
    if sys.platform.startswith("linux"):
        return int(value * 1024)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("results.json"),
        help="Output JSON path; all mathematical cases remain fixed.",
    )
    args = parser.parse_args()
    started = time.perf_counter()
    boundary = positive_boundary()
    rows = [check_exponent(j) for j in EXPONENTS]
    elapsed = time.perf_counter() - started
    check_count = boundary["check_count"] + sum(row["check_count"] for row in rows)
    result = {
        "title": "Exact finite witnesses for normalized Fourier-filter bounds",
        "author": "Dom the Developer",
        "document_date": "2026-12-06",
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "environment": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "arithmetic": "Python standard-library fractions.Fraction",
        },
        "verification_status": {
            "finite_rational_identities": "exact",
            "continuous_optimality_and_variance_theorems": "written proofs in README; not machine-formalized",
            "transcendental_functions_evaluated": False,
            "floating_point_mathematical_checks": False,
            "target_evaluation": False,
            "factor_routine": False,
            "persistent_index_bytes": 0,
        },
        "parameter_definition": (
            "j is a fixed exponent in the synthetic half-angle parameter t=2^(-j). "
            "It is not an RSA bit length or a target size."
        ),
        "fixed_exponents": list(EXPONENTS),
        "positive_boundary": boundary,
        "cases": rows,
        "summary": {
            "all_checks_passed": True,
            "fixed_parameter_cases": len(rows),
            "exact_check_count": check_count,
            "largest_j": max(EXPONENTS),
            "largest_recorded_fraction_component_bits": max(
                row["largest_recorded_fraction_component_bits"] for row in rows
            ),
            "validation_wall_seconds": elapsed,
            "whole_process_peak_rss_bytes": peak_rss_bytes(),
            "timing_and_memory_are_environment_measurements": True,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        f"PASS: {check_count} exact checks across {len(rows)} fixed j values "
        f"plus the positive boundary; {elapsed:.6f}s."
    )
    print(f"Results: {args.output}")


if __name__ == "__main__":
    main()
