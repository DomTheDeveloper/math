"""Interval audit for six fixed small fixtures; no general target interface.

Factors are supplied only to post-checks. mpmath.iv is the experimental
arithmetic trust boundary; this is not proof-assistant-verified computation.
"""
import heapq
import json
from fractions import Fraction
from pathlib import Path
import resource
import sys
import time

if not __debug__:
    raise RuntimeError("Run this certificate audit without Python's -O option.")

_start = time.perf_counter()
import mpmath
from mpmath import iv
IMPORT_SECONDS = time.perf_counter() - _start
FIXTURES = (15, 35, 143, 2491, 5183, 5353)
PRECISION_DPS = 50
MAX_PANELS = 100_000


def ratio(endpoint):
    sign, mantissa, exponent, _ = endpoint
    num = -mantissa if sign else mantissa
    return [str(num << exponent), "1"] if exponent >= 0 else [str(num), str(1 << -exponent)]


def record(value):
    return {"display": str(value), "lower_ratio": ratio(value._mpi_[0]),
            "upper_ratio": ratio(value._mpi_[1])}


def box(lower, upper):
    return iv.mpf([lower.a, upper.b])


def positive(value):
    return iv.mpf([max(iv.mpf(0), value.a), max(iv.mpf(0), value.b)])


def audit_integral(n):
    if n not in FIXTURES:
        raise ValueError("Only the six fixed toy fixtures are available.")
    iv.dps = PRECISION_DPS
    started = time.perf_counter()
    bits = n.bit_length()
    beta = 20 * n * (bits + 2)
    root = iv.sqrt(n)
    left = iv.sqrt(iv.mpf(n) / 2)
    length = root - left
    center = 2 * root
    z_floor = 2 / (iv.pi * iv.exp(1) * iv.sqrt(beta))
    mean_range = box(center, 3 * root / iv.sqrt(2))
    setup_seconds = time.perf_counter() - started
    evaluations = 0

    def panel(k, level):
        nonlocal evaluations
        evaluations += 1
        xa = left + length * (iv.mpf(k) / (1 << level))
        xb = left + length * (iv.mpf(k + 1) / (1 << level))
        x = box(xa, xb)
        energy = iv.sin(iv.pi * x) ** 2 + iv.sin(iv.pi * n / x) ** 2
        density = iv.sqrt(1 + (n / x ** 2) ** 2) * iv.exp(-beta * energy)
        mass = density * length / (1 << level)
        # H decreases on the domain. Its endpoint bounds reduce dependency loss.
        displacement = positive(box(xb + n / xb, xa + n / xa) - center)
        moment = displacement * mass
        priority = float((moment.delta + root * mass.delta).b)
        return (-priority, k, level, mass, moment)

    started = time.perf_counter()
    first = panel(0, 0)
    queue = [first]
    zl, zu, yl, yu = first[3].a, first[3].b, first[4].a, first[4].b
    succeeded = False
    while queue:
        z = box(zl, zu)
        z = iv.mpf([max(z.a, z_floor.a), z.b])
        y = positive(box(yl, yu))
        raw_mu = center + y / z
        mu = iv.mpf([max(mean_range.a, raw_mu.a), min(mean_range.b, raw_mu.b)])
        if mu.delta <= iv.mpf("0.125"):
            succeeded = True
            break
        if len(queue) >= MAX_PANELS:
            break
        _, k, level, old_z, old_y = heapq.heappop(queue)
        a, b = panel(2 * k, level + 1), panel(2 * k + 1, level + 1)
        # Accumulate directed endpoint sums separately to remove old uncertainty.
        zl += a[3].a + b[3].a - old_z.a
        zu += a[3].b + b[3].b - old_z.b
        yl += a[4].a + b[4].a - old_y.a
        yu += a[4].b + b[4].b - old_y.b
        heapq.heappush(queue, a)
        heapq.heappush(queue, b)
    row = {
        "N": n, "bits": bits, "beta": beta,
        "status": "enclosed" if succeeded else "panel_limit",
        "interval_panel_evaluations": evaluations, "final_panels": len(queue),
        "peak_live_panels": len(queue),
        "maximum_dyadic_level": max(item[2] for item in queue),
        "T_setup_seconds": setup_seconds, "T_online_seconds": time.perf_counter() - started,
        "S_index_bytes": 0, "denominator_floor": record(z_floor),
        "mu": record(mu), "Z": record(z), "centered_numerator": record(y),
    }
    if succeeded:
        sum_raw = mu + iv.mpf(["-0.125", "0.125"])
        sum_bound = iv.mpf([max(mean_range.a, sum_raw.a), min(mean_range.b, sum_raw.b)])
        row["sum_theorem_enclosure"] = record(sum_bound)
        row["Q_enclosure"] = record(positive(sum_bound * (sum_bound - 2 * root)))
    # Verify complete coverage with exact rational endpoints. Queue priorities
    # and panel order have no bearing on this certificate.
    partition_verify_start = time.perf_counter()
    endpoints = sorted((Fraction(k, 1 << level), Fraction(k + 1, 1 << level))
                       for _, k, level, _, _ in queue)
    assert endpoints[0][0] == 0 and endpoints[-1][1] == 1
    assert all(a[1] == b[0] for a, b in zip(endpoints, endpoints[1:]))
    row["partition_covers_domain_exactly"] = True
    row["T_partition_verify_seconds"] = time.perf_counter() - partition_verify_start
    return row, mu


def verify(n, mu):
    witnesses = {15: (3, 5), 35: (5, 7), 143: (11, 13),
                 2491: (47, 53), 5183: (71, 73), 5353: (53, 101)}
    started = time.perf_counter()
    q, p = witnesses[n]
    assert p * q == n and q < p < 2 * q
    assert mu.delta <= iv.mpf("0.125")
    interval = mu + iv.mpf(["-0.125", "0.125"])
    assert interval.a <= p + q <= interval.b
    return {"known_witness": [q, p], "known_sum": p + q,
            "sum_enclosure_contains_known_sum": True,
            "T_verify_seconds": time.perf_counter() - started}


def main():
    inputs = tuple(map(int, sys.argv[1:])) if len(sys.argv) > 1 else FIXTURES
    if any(n not in FIXTURES for n in inputs):
        raise SystemExit("Only the six fixed toy fixtures are available.")
    rows = []
    for n in inputs:
        row, mu = audit_integral(n)
        if row["status"] == "enclosed":
            verify_started = time.perf_counter()
            row.update(verify(n, mu))
            a = Fraction(*map(int, row["Q_enclosure"]["lower_ratio"]))
            b = Fraction(*map(int, row["Q_enclosure"]["upper_ratio"]))
            s = row["known_sum"]
            upper_root_test = s * s - a
            lower_root_test = s * s - b
            assert upper_root_test >= 0 and upper_root_test ** 2 >= 4 * s * s * n
            assert lower_root_test <= 0 or lower_root_test ** 2 <= 4 * s * s * n
            row["Q_contains_true_value_exact_rational_check"] = True
            row["T_verify_seconds"] = time.perf_counter() - verify_started + row["T_partition_verify_seconds"]
        rows.append(row)
        print(json.dumps({k: row[k] for k in ["N", "status", "interval_panel_evaluations",
              "final_panels", "T_online_seconds", "mu"]}), flush=True)
    result = {
        "scope": "Six fixed known-factor toy fixtures; no large-modulus trials.",
        "arithmetic": {"library": "mpmath", "version": mpmath.__version__,
                       "interval_decimal_precision": PRECISION_DPS,
                       "trust_boundary": "Experimental mpmath.iv; not formally verified."},
        "integrator_input": "N only, restricted to FIXTURES; witnesses used only afterward",
        "certificate": "Interval ranges on a complete dyadic partition and a proved denominator floor",
        "beta_rule": "20*N*(bitlength(N)+2)", "target_mu_width": "0.125",
        "T_build": "No compilation; interpreted Python.", "T_import_seconds": IMPORT_SECONDS,
        "S_index_bytes": 0,
        "S_peak_process_RSS_KiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "timing_note": "Observed wall time, not a large-input performance claim.",
        "results": rows,
    }
    filename = "toy_interval_results.json" if inputs == FIXTURES else "toy_interval_partial.json"
    Path(__file__).with_name(filename).write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
