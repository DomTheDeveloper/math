"""Fixed ablation: cancellation-free forms on four predeclared tiny inputs.

Dom the Developer. The only integrator inputs are 15, 35, 77 and 143. There is
no user input or factor-search interface. Known factors are consulted only in
post-verification. This is a direct centered integral, without a ratio.
Additional mass/width profiles describe the final certificate partition and
are never used to select panels, stop integration, or infer unknown factors.
mpmath.iv is an experimental arithmetic trust boundary, not formal verification.
"""
from fractions import Fraction
import heapq
import json
from pathlib import Path
import platform
import resource
import sys
import time

_import_started = time.perf_counter()
import mpmath
from mpmath import iv
IMPORT_SECONDS = time.perf_counter() - _import_started

FIXTURE_VALUES = (15, 35, 77, 143)
PRECISION_DPS = 50
MAX_PANELS = 20_000
MAX_ONLINE_SECONDS = 30


def require(condition, message):
    if condition is not True:
        raise ArithmeticError(message)


def fraction(endpoint):
    sign, mantissa, exponent, _ = endpoint
    numerator = -mantissa if sign else mantissa
    return (Fraction(numerator << exponent) if exponent >= 0
            else Fraction(numerator, 1 << -exponent))


def encoded(value):
    return [str(value.numerator), str(value.denominator)]


def record(value):
    return {"display": str(value),
            "lower_ratio": encoded(fraction(value._mpi_[0])),
            "upper_ratio": encoded(fraction(value._mpi_[1]))}


def box(lower, upper):
    return iv.mpf([lower.a, upper.b])


def nonnegative(value):
    zero = iv.mpf(0)
    return iv.mpf([max(zero, value.a), max(zero, value.b)])


def interval_max(a, b):
    return iv.mpf([max(a.a, b.a), max(a.b, b.b)])


def interval_min(a, b):
    return iv.mpf([min(a.a, b.a), min(a.b, b.b)])


def construct_certificate(N):
    require(type(N) is int and N in FIXTURE_VALUES, "Only the four predeclared tiny fixtures are supported")
    iv.dps = PRECISION_DPS
    setup_started = time.perf_counter()
    bits = N.bit_length()
    beta = 20 * N * (bits + 2)
    root = iv.sqrt(N)
    left = iv.sqrt(iv.mpf(N) / 2)
    length = root - left
    center = 2 * root
    sum_ceiling = 3 * root / iv.sqrt(2)
    prefactor = iv.sqrt(iv.pi * beta)
    allowed_sum_width = 1 / (64 * root)
    analytical_Q_error = iv.mpf(1) / 32
    setup_seconds = time.perf_counter() - setup_started
    evaluations = 0
    panel_profiles = {}

    def panel(k, level):
        nonlocal evaluations
        evaluations += 1
        denominator = 1 << level
        xa = left + length * (iv.mpf(k) / denominator)
        xb = left + length * (iv.mpf(k + 1) / denominator)
        x = box(xa, xb)
        energy = iv.sin(iv.pi * x) ** 2 + iv.sin(iv.pi * N / x) ** 2
        density = iv.sqrt(1 + (N / x ** 2) ** 2) * iv.exp(-beta * energy)
        # H decreases on the exact domain, so its exact endpoint values bound it.
        displacement = nonnegative(box((root - xb) ** 2 / xb, (root - xa) ** 2 / xa))
        contribution = displacement * density * length / denominator
        # Float conversion chooses refinement order only, never a bound.
        priority = float(contribution.delta.b)
        panel_profiles[(k, level)] = {
            "energy": energy,
            "mass": density * length / denominator,
        }
        return (-priority, k, level, contribution)

    def propagate(y):
        t0 = prefactor * y
        s0 = center + t0
        t = interval_min(nonnegative(sum_ceiling - center), nonnegative(t0))
        projected = center + t
        qstar = nonnegative(t * (center + t))
        total = nonnegative(qstar + iv.mpf([-analytical_Q_error.b,
                                            analytical_Q_error.b]))
        return s0, projected, qstar, total

    def meets_budget(s0, qstar, total):
        return bool(s0.delta.b <= allowed_sum_width.a
                    and qstar.delta.b < iv.mpf(1) / 16
                    and total.delta.b < iv.mpf(1) / 8)

    online_started = time.perf_counter()
    first = panel(0, 0)
    queue = [first]
    lower, upper = first[3].a, first[3].b
    status = "online_time_limit"
    while True:
        y = nonnegative(box(lower, upper))
        s0, projected, qstar, total = propagate(y)
        if meets_budget(s0, qstar, total):
            status = "enclosed"
            break
        if len(queue) >= MAX_PANELS:
            status = "panel_limit"
            break
        if time.perf_counter() - online_started >= MAX_ONLINE_SECONDS:
            break
        _, k, level, old = heapq.heappop(queue)
        del panel_profiles[(k, level)]
        a = panel(2 * k, level + 1)
        b = panel(2 * k + 1, level + 1)
        # Separate endpoint accumulators retain directed rounding under updates.
        lower += a[3].a + b[3].a - old.a
        upper += a[3].b + b[3].b - old.b
        heapq.heappush(queue, a)
        heapq.heappush(queue, b)
    online_seconds = time.perf_counter() - online_started

    verify_started = time.perf_counter()
    endpoints = sorted((Fraction(k, 1 << level), Fraction(k + 1, 1 << level))
                       for _, k, level, _ in queue)
    require(endpoints[0][0] == 0 and endpoints[-1][1] == 1,
            "Missing partition endpoint")
    require(all(a[1] == b[0] for a, b in zip(endpoints, endpoints[1:])),
            "Partition gap or overlap")
    # Fresh endpoint summation checks the incremental accumulator independently.
    fresh_lower, fresh_upper = iv.mpf(0), iv.mpf(0)
    for _, k, level, contribution in sorted(queue, key=lambda item: (item[2], item[1])):
        fresh_lower += contribution.a
        fresh_upper += contribution.b
    y = nonnegative(box(fresh_lower, fresh_upper))
    s0, projected, qstar, total = propagate(y)
    if status == "enclosed":
        require(meets_budget(s0, qstar, total), "Fresh sum no longer meets budget")
    lo, hi = fraction(total._mpi_[0]), fraction(total._mpi_[1])
    midpoint, radius = (lo + hi) / 2, (hi - lo) / 2
    s0_width = fraction(s0._mpi_[1]) - fraction(s0._mpi_[0])
    root_upper = fraction(root._mpi_[1])
    if status == "enclosed":
        require(s0_width <= Fraction(1, 64) / root_upper,
                "Exact sum width check failed")
        require(radius < Fraction(1, 16), "Exact final radius check failed")
    # Classify the complete final partition after integration has stopped.
    groups = {name: {"count": 0, "width": Fraction(0), "Y": iv.mpf(0),
                     "mass": iv.mpf(0)}
              for name in ("strictly_positive_energy_lower_bound", "energy_range_retains_zero")}
    for _, k, level, contribution in sorted(queue, key=lambda item: (item[2], item[1])):
        data = panel_profiles[(k, level)]
        energy_lower = fraction(data["energy"]._mpi_[0])
        require(energy_lower >= 0, "Negative energy enclosure endpoint")
        name = ("strictly_positive_energy_lower_bound" if energy_lower > 0
                else "energy_range_retains_zero")
        group = groups[name]
        group["count"] += 1
        group["width"] += Fraction(1, 1 << level)
        group["Y"] += contribution
        group["mass"] += data["mass"]
    require(sum(g["count"] for g in groups.values()) == len(queue), "Profile count mismatch")
    require(sum(g["width"] for g in groups.values()) == 1, "Profile width mismatch")
    profile = {}
    for name, group in groups.items():
        unit_width = group["width"]
        xwidth = length * (iv.mpf(unit_width.numerator) / unit_width.denominator)
        profile[name] = {
            "panels": group["count"],
            "fraction_of_parameter_domain_exact": encoded(unit_width),
            "total_x_width": record(xwidth),
            "sqrt_B_times_total_x_width": record(iv.sqrt(beta) * xwidth),
            "centered_integral_contribution": record(group["Y"]),
            "normalized_centered_contribution": record(prefactor * group["Y"]),
            "arclength_mass_contribution": record(group["mass"]),
            "normalized_mass_contribution": record(prefactor * group["mass"]),
        }
    verify_seconds = time.perf_counter() - verify_started
    result = {
        "status": status, "N": N, "bits": bits, "B": beta,
        "Y_B": record(y), "S0": record(s0), "S_star": record(projected),
        "Q_star": record(qstar), "Q_total": record(total),
        "root": record(root), "prefactor": record(prefactor),
        "analytical_Q_error_used": "strictly less than 1/32",
        "Q_midpoint_ratio": encoded(midpoint), "Q_radius_ratio": encoded(radius),
        "numerical_S0_midpoint_error_at_most_1_over_128_rootN": status == "enclosed",
        "final_Q_midpoint_error_strictly_less_than_1_over_16": status == "enclosed",
        "partition_covers_domain_exactly": True,
        "dyadic_leaves": [[k, level] for _, k, level, _ in
                          sorted(queue, key=lambda item: Fraction(item[1], 1 << item[2]))],
        "final_partition_profile": profile,
        "interval_panel_evaluations": evaluations, "final_panels": len(queue),
        "maximum_dyadic_level": max(item[2] for item in queue),
        "costs": {"T_setup_seconds": setup_seconds,
                  "T_online_seconds": online_seconds,
                  "T_partition_and_budget_verify_seconds": verify_seconds,
                  "S_index_bytes": 0, "peak_live_panels": len(queue)},
    }
    return result


def post_verify(row):
    # These known fixture factors are used only after integration is complete.
    N = row["N"]
    q, p = {15: (3, 5), 35: (5, 7), 77: (7, 11), 143: (11, 13)}[N]
    require(q * p == N and q < p < 2 * q, "Known witness failed")
    s = q + p
    lower = Fraction(*map(int, row["Q_total"]["lower_ratio"]))
    upper = Fraction(*map(int, row["Q_total"]["upper_ratio"]))
    top = s * s - lower
    bottom = s * s - upper
    require(top >= 0 and top * top >= 4 * s * s * N,
            "Exact Q lower bound does not contain known algebraic value")
    require(bottom <= 0 or bottom * bottom <= 4 * s * s * N,
            "Exact Q upper bound does not contain known algebraic value")
    row["post_verification"] = {
        "known_witness": [q, p], "known_sum": s,
        "Q_identity": f"{s*s} - {2*s}*sqrt({N})",
        "Q_containment_checked_by_exact_rational_squaring": True,
    }


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This fixed tiny-fixture audit accepts no input arguments.")
    rows = []
    for N in FIXTURE_VALUES:
        row = construct_certificate(N)
        post_started = time.perf_counter()
        if row["status"] == "enclosed":
            post_verify(row)
        post_seconds = time.perf_counter() - post_started
        row["costs"]["T_post_verify_seconds"] = post_seconds
        row["costs"]["T_verify_seconds"] = (
            row["costs"]["T_partition_and_budget_verify_seconds"] + post_seconds)
        row["costs"]["S_peak_process_RSS_KiB_at_end"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        rows.append(row)
        print(json.dumps({"status": row["status"], "N": N,
                          "panels": row["final_panels"],
                          "evaluations": row["interval_panel_evaluations"],
                          "T_online_seconds": row["costs"]["T_online_seconds"],
                          "S0": row["S0"]["display"],
                          "Q_total": row["Q_total"]["display"],
                          "zero_retaining_panels": row["final_partition_profile"]["energy_range_retains_zero"]["panels"],
                          "Q_radius_ratio": row["Q_radius_ratio"]}), flush=True)
    result = {
        "author": "Dom the Developer",
        "scope": "Four predeclared known tiny inputs only; no target interface or factor search.",
        "predeclared_inputs": list(FIXTURE_VALUES),
        "largest_bitlength": max(N.bit_length() for N in FIXTURE_VALUES),
        "integrator_input": "N only, restricted to the four fixed values; factors occur only in post-verification.",
        "construction": "Cancellation-free amplitude (sqrt(N)-x)^2/x at panel endpoints and Q=t*(2*sqrt(N)+t); exact same estimator. Mass profiles are diagnostic only.",
        "arithmetic": {"library": "mpmath", "version": mpmath.__version__,
                       "interval_decimal_precision": PRECISION_DPS,
                       "trust_boundary": "Experimental mpmath.iv; not formally verified.",
                       "priority_note": "Floating priority affects refinement order only."},
        "scalar_rounding": "Intervals enclose integration endpoints, sqrt, pi, prefactor, projection, and quadratic.",
        "certificate": "Panel interval ranges on an exact complete dyadic partition; directed endpoint sums; analytical Q error <1/32.",
        "partition_profile_scope": "Positive energy alone does not make a panel safely discardable; contributions and any omissions require their own error budget. Zero-retaining panels are interval dependency diagnostics, not factor-location outputs.",
        "resource_limits_per_input": {"maximum_panels": MAX_PANELS,
                                      "maximum_online_seconds": MAX_ONLINE_SECONDS},
        "T_build": "No compilation; interpreted Python. Interpreter startup not measured.",
        "T_import_seconds": IMPORT_SECONDS,
        "S_index_bytes": 0,
        "S_peak_process_RSS_KiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "python_version": platform.python_version(),
        "timing_scope": "Observed bounded run; imports separately; output serialization excluded; RSS is process-wide high-water mark; no scaling claim.",
        "formal_verification": False,
        "large_modulus_trials": 0,
        "efficient_evaluator_claimed": False,
        "results": rows,
    }
    destination = Path(__file__).with_name("cancellation_free_profiles_results.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    if any(row["status"] != "enclosed" for row in rows):
        raise SystemExit("At least one bounded fixture stopped without meeting its accuracy budget; all outcomes are recorded.")


if __name__ == "__main__":
    main()
