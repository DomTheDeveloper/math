"""Fixed geometric scaling study, by Dom the Developer.

All small prime factors are supplied. This script certifies their geometric
points; it contains no unknown-factor search, target argument, or selector.
"""
from fractions import Fraction
from itertools import combinations
from math import isqrt, log2
from pathlib import Path
from statistics import correlation, median
import json
import platform
import time
import tracemalloc

ROOT = Path(__file__).resolve().parent
PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
    61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
    131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191,
    193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257,
)
SMALL_FACTORS = (3, 7, 13, 29, 61, 127, 251, 509)
CONTROL_LARGER = {
    "3/2": (5, 11, 19, 43, 89, 191, 379, 761),
    "2": (7, 13, 29, 59, 127, 251, 503, 1019),
    "4": (13, 29, 53, 113, 241, 509, 1009, 2039),
    "8": (23, 53, 103, 233, 487, 1019, 2003, 4093),
}


def is_small_prime(n):
    """Exact check only for declared witnesses, all at most 4093."""
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def encoded(x):
    return [x.numerator, x.denominator]


def build(p, q):
    n, s, d = p * q, p + q, p - q
    return {
        "p": p, "q": q, "N": n, "bits": n.bit_length(), "S": s, "D": d,
        "u": encoded(Fraction(d, s)), "w": encoded(Fraction(2, s)),
        "v_squared": encoded(Fraction(4 * n, s * s)),
        "ratio": encoded(Fraction(p, q)),
    }


def verify(row):
    p, q, n, s, d = (row[k] for k in ("p", "q", "N", "S", "D"))
    u, w, v2, r = (Fraction(*row[k]) for k in ("u", "w", "v_squared", "ratio"))
    return {
        "product_and_domain": n == p * q and p > q > 1 and 0 < u < 1 and w > 0,
        "ellipse_membership": u * u + n * w * w == 1,
        "cone_membership": s == p + q and d == p - q and s * s - d * d == 4 * n,
        "circle_normalization": v2 == n * w * w and u * u + v2 == 1,
        "supplied_point_inverse": (1 + u) / w == p and (1 - u) / w == q,
        "ratio_coordinate_identity": r == Fraction(p, q)
            and u == (r - 1) / (r + 1) and v2 == 4 * r / (r + 1) ** 2,
    }


def run():
    tracemalloc.start()
    start = time.perf_counter()
    assert len(PRIMES) == len(set(PRIMES)) == 54
    assert tuple(n for n in range(3, 258, 2) if is_small_prime(n)) == PRIMES
    witnesses = set(PRIMES) | set(SMALL_FACTORS)
    witnesses.update(p for ps in CONTROL_LARGER.values() for p in ps)
    assert max(witnesses) == 4093 and all(is_small_prime(p) for p in witnesses)
    bank_pairs = {(p, q) for q, p in combinations(PRIMES, 2)}
    controls = [
        {"target_ratio": target, "size_step": j, "p": p, "q": q, "N": p * q}
        for target, ps in CONTROL_LARGER.items()
        for j, (p, q) in enumerate(zip(ps, SMALL_FACTORS))
    ]
    control_pairs = {(r["p"], r["q"]) for r in controls}
    pairs = sorted(bank_pairs | control_pairs, key=lambda pair: pair[0] * pair[1])
    setup_seconds = time.perf_counter() - start
    build_seconds = verify_seconds = 0.0
    first_certificate_seconds = None
    rows = []
    for p, q in pairs:
        stamp = time.perf_counter()
        row = build(p, q)
        build_seconds += time.perf_counter() - stamp
        stamp = time.perf_counter()
        checks = verify(row)
        assert len(checks) == 6 and all(checks.values()), (p, q, checks)
        verify_seconds += time.perf_counter() - stamp
        row["checks"] = checks
        rows.append(row)
        if first_certificate_seconds is None:
            first_certificate_seconds = time.perf_counter() - start
    certificate_wall_seconds = time.perf_counter() - start
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    by_pair = {(r["p"], r["q"]): r for r in rows}
    bank = [by_pair[pair] for pair in bank_pairs]
    family_summaries = []
    for target in CONTROL_LARGER:
        ratio0 = Fraction(target)
        u0 = (ratio0 - 1) / (ratio0 + 1)
        family = [r for r in controls if r["target_ratio"] == target]
        for row in family:
            point = by_pair[row["p"], row["q"]]
            ratio, u = Fraction(*point["ratio"]), Fraction(*point["u"])
            difference = u - u0
            assert difference == 2 * (ratio - ratio0) / ((1 + ratio) * (1 + ratio0))
            row.update({
                "bits": point["bits"], "actual_ratio": float(ratio),
                "u_float": float(u), "target_u_float": float(u0),
                "u_minus_target_exact": encoded(difference),
                "u_minus_target_float": float(difference),
                "ratio_deviation_identity_passed": True,
            })
        family_summaries.append({
            "target_ratio": target, "target_u_exact": encoded(u0), "cases": len(family),
            "N_min": min(r["N"] for r in family), "N_max": max(r["N"] for r in family),
            "max_abs_u_deviation": max(abs(r["u_minus_target_float"]) for r in family),
            "last_three_max_abs_u_deviation":
                max(abs(r["u_minus_target_float"]) for r in family if r["size_step"] >= 5),
        })
    bins = [{
        "bits": bits, "cases": sum(r["bits"] == bits for r in bank),
        "median_u": median(float(Fraction(*r["u"])) for r in bank if r["bits"] == bits),
    } for bits in sorted({r["bits"] for r in bank})]
    summary = {
        "author": "Dom the Developer", "date": "2026-12-07",
        "scope": "Supplied small prime pairs; exact geometric certificates and descriptive scaling. No unknown-factor selector or cryptographic target.",
        "bank_prime_count": len(PRIMES), "bank_prime_min": min(PRIMES), "bank_prime_max": max(PRIMES),
        "bank_pairs": len(bank_pairs), "control_observations": len(controls),
        "bank_control_overlap": len(bank_pairs & control_pairs), "unique_pairs": len(rows),
        "bits_min": min(r["bits"] for r in rows), "bits_max": max(r["bits"] for r in rows),
        "N_min": min(r["N"] for r in rows), "N_max": max(r["N"] for r in rows),
        "certificates_passed": len(rows), "exact_certificate_assertions_passed": len(rows) * 6,
        "ratio_deviation_assertions_passed": len(controls),
        "bank_log2N_u_correlation": correlation(
            [log2(r["N"]) for r in bank], [float(Fraction(*r["u"])) for r in bank]),
        "bank_bit_bins": bins, "ratio_control_families": family_summaries,
        "outline_scale_law": "w_N(u)=sqrt(1-u^2)/sqrt(N); sqrt(N)*w_N(u)=sqrt(1-u^2)",
        "point_ratio_law": "u=(r-1)/(r+1), v^2=4r/(r+1)^2, r=p/q",
        "cost_record": {
            "meaning": "Known-pair certificate preparation; not factor-recovery times.",
            "T_setup_seconds": setup_seconds, "T_build_seconds": build_seconds,
            "T_online_seconds": None,
            "T_online_scope": "Not applicable: no N-only selector or query algorithm was implemented.",
            "T_verify_seconds": verify_seconds,
            "certificate_pipeline_wall_seconds": certificate_wall_seconds,
            "first_certificate_seconds": first_certificate_seconds,
            "amortized_accounted_certificate_seconds": (setup_seconds + build_seconds + verify_seconds) / len(rows),
            "amortized_wall_seconds_per_certificate": certificate_wall_seconds / len(rows),
            "S_index_payload_bytes": len(json.dumps(rows, separators=(",", ":")).encode()),
            "S_index_scope": "Compact JSON certificate rows; no factor-search index.",
            "S_peak_traced_python_bytes": peak_bytes,
            "timing_scope": "One traced CPython run; excludes imports, summary statistics, control-deviation checks, serialization and plotting.",
            "peak_scope": "Setup, construction and six certificate checks; Python allocations, not process RSS.",
        },
        "environment": {"python": platform.python_version()},
        "limitations": [
            "The capped prime bank is not all semiprimes below its largest product.",
            "The control families deliberately approximate four chosen factor ratios.",
            "Continuous outline rescaling need not preserve integer or prime points.",
            "Plots use floating point; certificate equalities use exact Fraction arithmetic.",
            "No universal N-only selector, RSA-size extrapolation or factoring speedup is established.",
        ],
    }
    (ROOT / "results.json").write_text(json.dumps({
        "summary": summary, "declared_primes": PRIMES,
        "ratio_controls": controls, "certificates": rows,
    }, indent=2) + "\n")
    (ROOT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({k: summary[k] for k in (
        "bank_pairs", "control_observations", "bank_control_overlap", "unique_pairs",
        "bits_min", "bits_max", "N_max", "certificates_passed",
        "exact_certificate_assertions_passed", "ratio_deviation_assertions_passed",
        "bank_log2N_u_correlation", "ratio_control_families", "cost_record",
    )}, indent=2))


if __name__ == "__main__":
    run()
