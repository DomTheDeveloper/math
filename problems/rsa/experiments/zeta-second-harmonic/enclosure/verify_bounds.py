#!/usr/bin/env python3
"""Fixed exact arithmetic checks for a conditional Gaussian enclosure schedule.

By Dom the Developer.

No target or function-value input is accepted. No F values, quadrature nodes,
or factors are computed. Passing these checks does not produce a coefficient
certificate: a certified radius for the whole finite weighted sum is still
an external premise.
"""
import argparse
from datetime import datetime, timezone
from fractions import Fraction
import json
from math import isqrt
from pathlib import Path
import platform
import sys
import time

try:
    import resource
except ImportError:
    resource = None

FIXED_EVEN_B = (2, 4, 8, 16, 32, 64, 128, 512, 1024, 2048, 8192)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def ratio_summary(value):
    """Summarize a positive exact ratio without huge decimal expansions."""
    require(isinstance(value, Fraction) and value > 0, "positive Fraction required")
    n, d = value.numerator, value.denominator
    exponent = n.bit_length() - d.bit_length()
    covered = n <= (d << exponent) if exponent >= 0 else (n << -exponent) <= d
    exponent += 0 if covered else 1
    result = {
        "numerator_bit_length": n.bit_length(),
        "denominator_bit_length": d.bit_length(),
        "at_most_one": value <= 1,
        "exact_dyadic_upper_bound": {"base": 2, "exponent": exponent},
    }
    if max(n.bit_length(), d.bit_length()) <= 128:
        result["exact_fraction"] = f"{n}/{d}"
    return result


def peak_rss_bytes():
    if resource is None:
        return None
    raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform.startswith("linux"):
        return int(raw * 1024)
    if sys.platform == "darwin":
        return int(raw)
    return None


def run_checks():
    started = time.perf_counter()
    rows = []
    for b in FIXED_EVEN_B:
        require(b >= 2 and b % 2 == 0, "fixed b must be even and at least two")
        for mode, r in (("half_bit_accuracy", b // 2), ("full_bit_accuracy", b)):
            N = (1 << b) - 1
            radicand = 4 * b + 2 * r + 8
            s = isqrt(radicand - 1) + 1
            square = s * s
            k = (5 * b + 2 * r + 5) // 6 + 3
            tau = (N + 1) * s
            h = Fraction(1, k)
            M = (N + 1) * square * k
            nodes = 2 * M + 1
            eps = Fraction(1, 1 << r)
            budget = eps / 8
            require(2 <= N < (1 << b), "synthetic integer outside its bit range")
            require((s - 1) ** 2 < radicand <= square, "square-root ceiling failed")
            require(6 * (k - 4) < 5 * b + 2 * r <= 6 * (k - 3), "k ceiling failed")
            require(2 * (3 * k - 1) >= 5 * b + 2 * r + 16, "alias exponent budget failed")
            require(Fraction(tau * s) / h == M and M * h == tau * s, "exact grid identities failed")
            require(M <= 72 * N * (b + r) ** 2, "general node-count bound failed")

            # e>2 and rounding down s^2/2 give a rational upper envelope.
            floor_exponent = square // 2
            dyadic = Fraction(2 * N * N, 1 << floor_exponent)
            # exp(1/8)<2, pi>3, e>2, N>=2, and N<2^b give this envelope.
            alias = Fraction(19 * (1 << ((5 * b) // 2)), (1 << (3 * k)) - 1)
            require(dyadic <= budget, "smoothing/tail envelope exceeded eps/8")
            require(alias <= budget, "alias envelope exceeded eps/8")
            # The added budget is a premise, not a computed evaluation radius.
            conditional_total = 2 * dyadic + alias + budget
            require(conditional_total <= eps / 2, "conditional total exceeded eps/2")

            rows.append({
                "b": b, "r": r, "mode": mode,
                "synthetic_N": {"expression": f"2^{b} - 1", "bit_length": N.bit_length()},
                "epsilon": {"expression": f"2^(-{r})"},
                "radicand": radicand, "s": s, "s_squared": square,
                "floor_s_squared_over_two": floor_exponent, "k": k,
                "tau": {"expression": f"2^{b} * {s}", "bit_length": tau.bit_length()},
                "h": {"numerator": 1, "denominator": k},
                "M": {"expression": f"2^{b} * {square} * {k}", "bit_length": M.bit_length(), "ceiling_is_redundant": True},
                "grid_node_count": {"expression": f"2 * (2^{b} * {square} * {k}) + 1", "bit_length": nodes.bit_length(), "allocated_nodes": 0},
                "node_index_bit_length": M.bit_length(),
                "dyadic_envelope": {
                    "covers": ["global_smoothing", "discrete_tail"],
                    "expression": f"2 * (2^{b} - 1)^2 / 2^{floor_exponent}",
                    "ratio_to_epsilon_over_eight": ratio_summary(dyadic / budget),
                    "budget_passed": True,
                },
                "alias_envelope": {
                    "expression": f"19 * 2^{(5 * b) // 2} / (2^{3 * k} - 1)",
                    "ratio_to_epsilon_over_eight": ratio_summary(alias / budget),
                    "budget_passed": True,
                },
                "conditional_total": {
                    "assumed_evaluation_radius": "epsilon/8 for the complete finite weighted sum",
                    "ratio_to_epsilon_over_two": ratio_summary(conditional_total / (eps / 2)),
                    "budget_passed": True,
                },
                "integer_parameter_relations_passed": True,
                "M_at_most_72_N_b_plus_r_squared": True,
            })
    elapsed = time.perf_counter() - started
    return {
        "schema_version": 1,
        "author": "Dom the Developer",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "verification_kind": "exact_finite_parameter_arithmetic",
        "all_passed": True, "case_count": len(rows),
        "fixed_even_b": list(FIXED_EVEN_B), "r_modes": ["b/2", "b"],
        "arithmetic": "Python integers, math.isqrt, and fractions.Fraction; no floating-point bounds",
        "analytic_premises": [
            "F(z)=zeta''(z)/zeta(z) has a nonnegative absolutely convergent Dirichlet series for Re(z)>1",
            "F(2)<2, F(3/2)<17, F(5/2)<1",
            "e>2, exp(1/8)<2, pi>3",
            "The Gaussian identity, the stated Mills tail bound, and the analytic-strip alias bound",
        ],
        "evaluation_radius_verified": False,
        "coefficient_enclosure_produced": False,
        "scope": "Finite exact parameter envelopes only. The written proof covers the full domain. The coefficient-error conclusion is conditional on an external certified radius for the complete finite weighted sum.",
        "cost": {
            "parameter_checks_seconds": elapsed,
            "timing_scope": "Fixed parameter arithmetic and result construction only; excludes JSON file writing.",
            "whole_process_peak_rss_bytes": peak_rss_bytes(),
            "memory_scope": "Whole Python process including imports; only fixed parameter arithmetic was executed. No grid nodes or integrand values were allocated.",
            "persistent_lookup_index_bytes": 0,
            "integrand_evaluations": 0,
            "allocated_quadrature_nodes": 0,
        },
        "environment": {"python": platform.python_version(), "platform": platform.platform()},
        "cases": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("bounds_results.json"), help="JSON output path; cases remain fixed")
    args = parser.parse_args()
    result = run_checks()
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Passed {result['case_count']} fixed exact cases; wrote {args.output}")
    print("No F evaluation or certified coefficient enclosure was performed.")


if __name__ == "__main__":
    main()
