#!/usr/bin/env python3
"""Fixed interval diagnostic for N=2491=53*47 and integer B=697480.

This fixture uses 65 fixed quadrature nodes. It does not search for factors,
evaluate true integrals, or accept targets. mpmath.iv supplies outward interval
arithmetic; its implementation is not formally verified. See the companion
sampling_derivation.md for the analytic assumptions and deductions.
"""

from __future__ import annotations

import json
from pathlib import Path
import platform
import sys
import time

import mpmath


N = 2491
KNOWN_P = 53
KNOWN_Q = 47
B = 20 * N * (N.bit_length() + 2)
FINE_PANELS = 64
NESTED_PANELS = (4, 8, 16, 32, 64)
INTERVAL_DECIMAL_DIGITS = 60


def main() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("This bounded fixture accepts no target or other arguments.")
    start_wall = time.perf_counter()
    start_cpu = time.process_time()
    iv = mpmath.iv
    iv.dps = INTERVAL_DECIMAL_DIGITS
    checks: list[str] = []

    def rat(numerator: int, denominator: int = 1):
        return iv.mpf(numerator) / iv.mpf(denominator)

    def require(condition, name: str) -> None:
        # Overlapping interval comparisons can return None; they must fail.
        if condition is not True:
            raise ArithmeticError(f"Interval inequality not established: {name}")
        checks.append(name)

    require(N == KNOWN_P * KNOWN_Q, "fixed known factor product")
    require(KNOWN_Q < KNOWN_P < 2 * KNOWN_Q, "fixed balanced promise")
    require(B == 697480, "fixed exact integer B = 697480")
    require(iv.mpf(B) > 20 * N * iv.ln(4 * N), "B > original beta_N")

    root = iv.sqrt(N)
    left = iv.sqrt(rat(N, 2))
    width = root - left
    xs = [left + rat(j, FINE_PANELS) * width
          for j in range(FINE_PANELS + 1)]
    energies = [iv.sin(iv.pi * x) ** 2 + iv.sin(iv.pi * N / x) ** 2
                for x in xs]
    star = FINE_PANELS // 4
    best_energy = energies[star]
    best_h = xs[star] + N / xs[star]

    # Every threshold is rational. There are no binary floating-point
    # literals in the mathematical inequalities.
    require(best_energy > rat(2199, 50000), "best energy > 0.04398")
    require(best_energy < rat(11, 250), "best energy < 0.044")
    require(best_h > rat(10290621, 100000), "best H > 102.90621")
    require(best_h < rat(10290623, 100000), "best H < 102.90623")
    gap = rat(171, 5000)
    for j in range(FINE_PANELS + 1):
        if j != star:
            require(energies[j] - best_energy > gap,
                    f"energy gap at fine node {j} > 0.0342")

    for panels in NESTED_PANELS:
        require(FINE_PANELS % panels == 0, f"grid {panels} nested in grid 64")
        require(panels % 4 == 0, f"grid {panels} contains the common best node")

    # The common best node is interior. Endpoint coefficients are <=1;
    # global arclength weight bounds give w_j/w_star <= sqrt(5/2).
    relative_weight_sum_bound = (
        FINE_PANELS * iv.sqrt(rat(5, 2)) * iv.exp(-B * gap)
    )
    moment_error_bound = root * relative_weight_sum_bound
    require(moment_error_bound < iv.mpf(10) ** -10000,
            "each discrete moment differs from H(best) by < 10^-10000")
    grid_z_upper_bound = (
        iv.sqrt(5) * width * iv.exp(-B * rat(2199, 50000))
    )
    require(grid_z_upper_bound < iv.mpf(10) ** -13000,
            "each discrete normalizer < 10^-13000")
    true_z_lower_bound = 2 / (iv.pi * iv.exp(1) * iv.sqrt(B))
    require(true_z_lower_bound > rat(28, 100000),
            "analytic true normalizer lower bound > 0.00028")

    # Uses the stated finite-moment theorem for every B >= beta_N.
    true_mu_upper = rat(KNOWN_P + KNOWN_Q) + rat(1, 8)
    require(best_h - moment_error_bound - true_mu_upper > rat(6953, 2500),
            "each discrete moment exceeds true moment by > 2.7812")

    # Two additional trigonometric evaluations check the false stationary
    # point at sqrt(N). Its energy is already in the 65-node array.
    endpoint_curvature = (
        4 * iv.pi ** 2 * iv.cos(2 * iv.pi * root)
        + 2 * iv.pi / root * iv.sin(2 * iv.pi * root)
    )
    require(energies[-1] > rat(1559, 10000), "endpoint energy > 0.1559")
    require(energies[-1] < rat(156, 1000), "endpoint energy < 0.1560")
    require(endpoint_curvature > rat(33), "endpoint second derivative > 33")
    require(endpoint_curvature < rat(34), "endpoint second derivative < 34")

    results = {
        "status": "PASS",
        "scope": "One fixed known-factor 12-bit fixture; no factor search or true integral evaluation.",
        "arithmetic_caveat": "Outward interval checks using mpmath.iv; the arithmetic backend is not formally verified.",
        "fixture": {
            "N": N, "N_bit_length": N.bit_length(),
            "known_p": KNOWN_P, "known_q": KNOWN_Q,
            "known_sum": KNOWN_P + KNOWN_Q,
            "B": B, "B_definition": "20*N*(bit_length(N)+2)",
            "fine_panels": FINE_PANELS,
            "fine_node_count": FINE_PANELS + 1,
            "nested_panels": list(NESTED_PANELS),
            "common_best_fine_node": star,
        },
        "environment": {
            "python_version": platform.python_version(),
            "python_implementation": platform.python_implementation(),
            "mpmath_version": mpmath.__version__,
            "interval_decimal_digits": iv.dps,
            "interval_precision_bits": iv.prec,
        },
        "outward_interval_display": {
            "best_x": str(xs[star]), "best_energy": str(best_energy),
            "best_H": str(best_h),
            "relative_weight_sum_bound": str(relative_weight_sum_bound),
            "discrete_moment_deviation_bound": str(moment_error_bound),
            "discrete_normalizer_upper_bound": str(grid_z_upper_bound),
            "true_normalizer_lower_bound": str(true_z_lower_bound),
            "endpoint_energy": str(energies[-1]),
            "endpoint_second_derivative": str(endpoint_curvature),
        },
        "deductions": {
            "discrete_moment_to_best_H": "< 10^-10000 for each of five grids",
            "pairwise_discrete_moment_difference": "< 2 * 10^-10000",
            "discrete_moment_to_true_moment": "> 2.7812, conditional on the stated finite-moment theorem for B >= beta_N",
            "discrete_normalizer": "< 10^-13000 for each grid",
            "true_normalizer": "> 0.00028 by analytic lower bound",
            "endpoint_dynamics": "sqrt(N) is a strict false local minimum attracting nearby gradient descent from the left",
        },
        "cost": {
            "energy_node_evaluations": FINE_PANELS + 1,
            "sine_calls_for_node_energies": 2 * (FINE_PANELS + 1),
            "additional_dynamics_trigonometric_calls": 2,
            "true_integral_evaluations": 0,
            "numerical_discrete_moment_evaluations": 0,
            "interval_inequalities_and_structural_checks": len(checks),
            "elapsed_wall_seconds": time.perf_counter() - start_wall,
            "elapsed_cpu_seconds": time.process_time() - start_cpu,
            "timing_note": "One diagnostic run, not a performance benchmark or complexity result.",
        },
        "checks_passed": checks,
    }
    output = Path(__file__).with_name("sampling_results.json")
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: fixed N={N}, B={B}, {len(xs)} energy nodes, {len(checks)} checks.")
    print("Five nested moments agree within 2*10^-10000 but miss the true moment by >2.7812.")
    print("Their normalizers are <10^-13000; analytic true normalizer is >0.00028.")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
