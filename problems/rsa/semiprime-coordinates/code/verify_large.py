#!/usr/bin/env python3
"""Exact checks on fixed public known-factor products through 4096 bits.

The coordinate prefix is encoded from the supplied construction factors.
No N-only prefix evaluator or arbitrary-input factoring command is provided.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import statistics
import time
import tracemalloc
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
WIDTHS = (128, 256, 512, 1024, 2048, 4096)
PAIRS_PER_WIDTH = 2
SEED_PREFIX = "semiprime-coordinate-large-fixtures/v1"
MAX_CANDIDATES = 100_000


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def triangle(r: int) -> int:
    return r * (r + 1) // 2


def encode(p: int, q: int) -> int:
    require(p > q >= 2, "The coordinate requires p > q >= 2.")
    return triangle(p - 3) + q - 1


def row(j: int) -> int:
    require(j >= 1, "Indices begin at one.")
    return (1 + math.isqrt(8 * j - 7)) // 2 + 2


def decode(j: int) -> tuple[int, int]:
    p = row(j)
    return p, j - triangle(p - 3) + 1


def candidate_rows(n: int, lower: int, upper: int) -> tuple[int, int]:
    """Intersect a supplied interval with possible larger-factor rows."""
    require(lower <= upper and upper >= 1, "The coordinate interval is empty.")
    return max(row(max(1, lower)), math.isqrt(n) + 1), min(row(upper), n // 2)


def prefix_decode(n: int, prefix: int) -> tuple[int, int] | None:
    """Decode a SUPPLIED certified prefix for an odd promised semiprime."""
    require(n > 1 and n % 2 == 1 and prefix >= 0, "Expected odd N and a prefix.")
    shift = math.isqrt(n).bit_length() - 1
    lower, upper = prefix << shift, ((prefix + 1) << shift) - 1
    if upper < 1:
        return None
    lo, hi = candidate_rows(n, lower, upper)
    require(hi - lo + 1 <= 2, "The dyadic-bin row bound failed.")
    p = lo | 1
    if p > hi:
        return None
    q, remainder = divmod(n, p)
    return (p, q) if remainder == 0 and p > q >= 2 else None


def curvature_sign(n: int) -> str:
    """Exact sign of V_N''(sqrt(N)); the manuscript proves this criterion."""
    require(n >= 1, "Expected positive N.")
    s = math.isqrt(n)
    r = n - s * s
    return "positive" if 16 * r < 8 * s + 1 or 16 * r > 24 * s + 9 else "negative"


def small_primes(limit: int = 2000) -> tuple[int, ...]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = b"\x00" * len(flags[p * p::p])
    return tuple(p for p in range(3, limit + 1, 2) if flags[p])


def discover_prime(bits: int, seed: str, excluded: set[int]) -> tuple[dict, dict]:
    """Bounded deterministic discovery of one public fixture prime."""
    started = time.perf_counter_ns()
    k_bits = min(32, bits // 2)
    exponent = bits - k_bits
    floor, span = 3 << (k_bits - 2), 1 << (k_bits - 2)
    start = (floor + int.from_bytes(hashlib.sha256(seed.encode("ascii")).digest(), "big") % span) | 1
    residues = tuple((ell, pow(2, exponent, ell)) for ell in small_primes())
    mod12, tests = pow(2, exponent, 12), 0
    for offset in range(MAX_CANDIDATES):
        k = floor + ((start - floor + 2 * offset) % span)
        # For fixed witness 3, omit quadratic-residue and divisible-by-3 cases.
        if (k * mod12 + 1) % 12 != 5:
            continue
        if any((k * power + 1) % ell == 0 for ell, power in residues):
            continue
        value = (k << exponent) + 1
        if value in excluded:
            continue
        tests += 1
        if pow(3, (value - 1) // 2, value) == value - 1:
            require(value.bit_length() == bits, "Prime bit width changed.")
            cert = {"value": str(value), "k": str(k), "exponent": exponent,
                    "witness": 3, "factor_bits": bits, "seed": seed,
                    "candidate_positions_examined": offset + 1,
                    "modular_witness_tests": tests}
            measured = {"seed": seed, "T_build_seconds": (time.perf_counter_ns() - started) / 1e9}
            return cert, measured
    raise RuntimeError("Fixed fixture construction exceeded its candidate budget.")


def verify_prime(cert: dict) -> int:
    value, k = int(cert["value"]), int(cert["k"])
    e, a = cert["exponent"], cert["witness"]
    require(isinstance(e, int) and e >= 1, "Invalid Proth exponent.")
    require(k > 0 and k % 2 == 1 and k < 1 << e, "Invalid Proth k.")
    require(value == (k << e) + 1, "Certificate formula mismatch.")
    require(value.bit_length() == cert["factor_bits"], "Prime bit width mismatch.")
    require(pow(a, (value - 1) // 2, value) == value - 1, "Proth witness failed.")
    return value


def environment() -> dict:
    return {"python": platform.python_version(), "implementation": platform.python_implementation(),
            "system": platform.system(), "machine": platform.machine(),
            "timing_clock": "time.perf_counter_ns"}


def build_fixtures() -> tuple[dict, dict]:
    fixtures, observations, excluded = [], [], set()
    for width in WIDTHS:
        for pair in range(PAIRS_PER_WIDTH):
            certs, timings = [], []
            for side in ("a", "b"):
                seed = f"{SEED_PREFIX}/{width}/{pair}/{side}"
                cert, measured = discover_prime(width // 2, seed, excluded)
                excluded.add(int(cert["value"]))
                certs.append(cert)
                timings.append(measured)
            qcert, pcert = sorted(certs, key=lambda c: int(c["value"]))
            p, q = int(pcert["value"]), int(qcert["value"])
            n = p * q
            require(n.bit_length() == width, "Product width differs from its label.")
            label = f"proth-{width}-{pair + 1}"
            fixtures.append({"label": label, "N": str(n), "N_bits": width,
                             "p_certificate": pcert, "q_certificate": qcert})
            observations.append({"label": label, "prime_discovery": timings,
                                 "T_build_seconds": sum(t["T_build_seconds"] for t in timings)})
            print(f"constructed {label}: public {width // 2}-bit factors", flush=True)
    return {
        "schema_version": 1, "seed_prefix": SEED_PREFIX, "product_bit_widths": list(WIDTHS),
        "pairs_per_width": PAIRS_PER_WIDTH, "discovery_candidate_budget_per_prime": MAX_CANDIDATES,
        "purpose": "Public structured known-factor arithmetic fixtures; not cryptographic key generation.",
        "primality_certificate": "Proth: odd 0 < k < 2^e and a^((P-1)/2) == -1 mod P, P=k*2^e+1.",
        "fixtures": fixtures,
    }, {
        "schema_version": 1, "evidence_kind": "Measured fixture construction, separate from factor retrieval",
        "created_utc": datetime.now(timezone.utc).isoformat(), "environment": environment(),
        "observations": observations,
    }


def boundary_checks() -> dict:
    row_count = pair_count = interval_count = odd_prefix_count = 0
    for p in range(3, 513):
        lower, upper = triangle(p - 3) + 1, triangle(p - 2)
        require(row(lower) == row(upper) == p, "Row endpoint check failed.")
        require(row(upper + 1) == p + 1, "Upper row transition failed.")
        if lower > 1:
            require(row(lower - 1) == p - 1, "Lower row transition failed.")
        row_count += 1
    for p in range(3, 101):
        for q in range(2, p):
            n, j = p * q, encode(p, q)
            s = math.isqrt(n)
            require(decode(j) == (p, q), "Small integer-pair round trip failed.")
            shift = s.bit_length() - 1
            prefix = j >> shift
            intervals = ((j, j), (j - s + 1, j), (j - s, j), (j, j + s),
                         (j - s // 2, j + (s - s // 2)),
                         (prefix << shift, ((prefix + 1) << shift) - 1))
            for lower, upper in intervals:
                lo, hi = candidate_rows(n, lower, upper)
                require(lo <= p <= hi and hi - lo + 1 <= 2, "Width-s interval check failed.")
                interval_count += 1
            lo, hi = candidate_rows(n, j, j + s + 1)
            require(lo <= p <= hi and hi - lo + 1 <= 3, "Width-(s+1) interval check failed.")
            interval_count += 1
            if n % 2:
                require(prefix_decode(n, prefix) == (p, q), "Small odd prefix decode failed.")
                odd_prefix_count += 1
            pair_count += 1
    n, s = 15, 3
    lower, upper = 3, 7
    lo, hi = candidate_rows(n, lower, upper)
    require(upper - lower == s + 1 and hi - lo + 1 == 3
            and lower <= encode(5, 3) <= upper, "Three-row boundary changed.")
    named = {"N": 323, "p": 19, "q": 17, "J": 152, "s": 17, "k": 4, "C": 9,
             "A": 144, "B": 159, "raw_rows": [19, 20], "parity_selected_p": 19}
    require(encode(19, 17) == 152 and candidate_rows(323, 144, 159) == (19, 20)
            and prefix_decode(323, 9) == (19, 17), "N=323 two-row regression failed.")
    return {"integer_pair_round_trips": pair_count, "small_pair_maximum_p": 100,
            "row_boundary_values_of_p": row_count, "maximum_boundary_p": 512,
            "certified_intervals_checked": interval_count, "odd_product_prefix_decodes": odd_prefix_count,
            "width_s_plus_one_three_row_example": {"N": n, "s": s, "A": lower, "B": upper,
                "first_p_row": lo, "last_p_row": hi, "selected_J": encode(5, 3), "contains_selected_J_claimed": True},
            "two_row_odd_semiprime_regression": named}


def exact_checks(fixture_file: dict) -> dict:
    fixtures = fixture_file["fixtures"]
    require(len(fixtures) == len(WIDTHS) * PAIRS_PER_WIDTH, "Fixed cohort size changed.")
    rows = []
    for fixture in fixtures:
        p = verify_prime(fixture["p_certificate"])
        q = verify_prime(fixture["q_certificate"])
        n = int(fixture["N"])
        require(p > q >= 2 and p * q == n, "Known prime product mismatch.")
        require(n.bit_length() == fixture["N_bits"], "Product bit width mismatch.")
        require(p.bit_length() == q.bit_length() == n.bit_length() // 2, "Factor widths differ.")
        s = math.isqrt(n)
        remainder = n - s * s
        require(remainder > 0, "Distinct prime products cannot be squares.")
        j = encode(p, q)
        require(decode(j) == (p, q), "Full-coordinate round trip failed.")
        shift = s.bit_length() - 1
        prefix = j >> shift
        lower, upper = prefix << shift, ((prefix + 1) << shift) - 1
        lo, hi = candidate_rows(n, lower, upper)
        odd_lo = lo | 1
        odd_count = 0 if odd_lo > hi else (hi - odd_lo) // 2 + 1
        require(lower <= j <= upper and upper - lower <= s, "Coordinate bin width failed.")
        require(lo <= p <= hi and hi - lo + 1 <= 2 and odd_count == 1, "Candidate bound failed.")
        recovered = prefix_decode(n, prefix)
        require(recovered == (p, q) and recovered[0] * recovered[1] == n, "Prefix recovery failed.")
        require(prefix.bit_length() <= n.bit_length() // 2, "Balanced prefix size bound failed.")
        require(8 * j < n * n, "Original coordinate-size bound failed.")
        # Exact rational enclosure of fractional sqrt(N), with no floating root.
        require((s * (2 * s + 1) + remainder) ** 2 < n * (2 * s + 1) ** 2,
                "Fractional-root lower enclosure failed.")
        require((s * (2 * s) + remainder) ** 2 > n * (2 * s) ** 2,
                "Fractional-root upper enclosure failed.")
        for boundary_p in (p - 1, p, p + 1):
            require(row(triangle(boundary_p - 3) + 1) == boundary_p and
                    row(triangle(boundary_p - 2)) == boundary_p, "Large row endpoint failed.")
        shift12 = shift + 12
        prefix12 = j >> shift12
        lo12, hi12 = candidate_rows(n, prefix12 << shift12, ((prefix12 + 1) << shift12) - 1)
        require(lo12 <= p <= hi12 and hi12 - lo12 + 1 <= 4097, "Additional-bits bound failed.")
        rows.append({
            "label": fixture["label"], "N_bits": n.bit_length(), "p_bits": p.bit_length(),
            "q_bits": q.bit_length(), "J_bits": j.bit_length(), "discarded_low_bits": shift,
            "prefix_bits": prefix.bit_length(), "J": str(j), "prefix": str(prefix),
            "interval_A": str(lower), "interval_B": str(upper),
            "raw_larger_factor_candidates": hi - lo + 1, "odd_larger_factor_candidates": odd_count,
            "full_coordinate_round_trip": True, "supplied_prefix_round_trip": True,
            "product_verified": True,
            "additional_12_bits_discarded": {
                "prefix_bits": prefix12.bit_length(), "raw_rows": hi12 - lo12 + 1,
                "odd_rows": (hi12 - (lo12 | 1)) // 2 + 1 if (lo12 | 1) <= hi12 else 0,
                "known_p_contained": True, "full_candidate_scan_performed": False},
            "N_only_symmetry_curvature_sign": curvature_sign(n),
            "symmetry_equilibrium_is_nonfactor": True,
            "fractional_square_root_rational_bracket_verified": True,
            "large_row_endpoints_checked": 6})
    require([r["N_bits"] for r in rows] == [w for w in WIDTHS for _ in range(PAIRS_PER_WIDTH)],
            "Fixed bit-width order changed.")
    return {
        "schema_version": 1,
        "evidence_kind": "Exact integer arithmetic on fixed constructed known-prime products",
        "cohort_size": len(rows), "certified_prime_factors": 2 * len(rows),
        "maximum_N_bits": max(r["N_bits"] for r in rows),
        "small_boundary_checks": boundary_checks(), "cases": rows,
        "scope": {"coordinate_computed_using_known_construction_factors": True,
                  "curvature_sign_computed_from_N_alone": True,
                  "N_only_prefix_evaluator_implemented": False,
                  "unknown_factor_retrieval_benchmark": False,
                  "arbitrary_input_factoring_interface": False, "formal_kernel_check_claimed": False}}


def median_seconds(operation, repetitions: int) -> float:
    samples = []
    for _ in range(repetitions):
        begin = time.perf_counter_ns()
        operation()
        samples.append(time.perf_counter_ns() - begin)
    return statistics.median(samples) / 1e9


def peak_python_bytes(operation) -> int:
    tracemalloc.start()
    try:
        operation()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def benchmarks(fixture_file: dict, generation: dict | None) -> dict:
    observations = []
    builds = {} if generation is None else {
        r["label"]: r["T_build_seconds"] for r in generation["observations"]}
    for fixture in fixture_file["fixtures"]:
        n = int(fixture["N"])
        p = int(fixture["p_certificate"]["value"])
        q = int(fixture["q_certificate"]["value"])
        prefix = encode(p, q) >> (math.isqrt(n).bit_length() - 1)
        cert_op = lambda: (verify_prime(fixture["p_certificate"]), verify_prime(fixture["q_certificate"]))
        encode_op = lambda: encode(p, q) >> (math.isqrt(n).bit_length() - 1)
        decode_op = lambda: prefix_decode(n, prefix)
        classify_op = lambda: curvature_sign(n)
        verify_op = lambda: p * q == n
        setup_cert = median_seconds(cert_op, 3)
        setup_prefix = median_seconds(encode_op, 101)
        observations.append({
            "label": fixture["label"], "N_bits": n.bit_length(),
            "T_build_seconds_fixture_discovery_observed": builds.get(fixture["label"]),
            "T_setup_seconds_certificate_verification_median": setup_cert,
            "T_setup_seconds_prefix_from_known_factors_median": setup_prefix,
            "T_setup_seconds_sum_of_component_medians": setup_cert + setup_prefix,
            "T_online_seconds_supplied_prefix_decode_median": median_seconds(decode_op, 101),
            "T_online_seconds_N_only_curvature_median": median_seconds(classify_op, 101),
            "T_verify_seconds_product_median": median_seconds(verify_op, 101),
            "S_index_lookup_table_entries": 0,
            "S_index_supplied_prefix_payload_bits": prefix.bit_length(),
            "S_index_supplied_prefix_payload_bytes_ceil": (prefix.bit_length() + 7) // 8,
            "S_peak_bytes_Python_allocations_supplied_prefix_decode": peak_python_bytes(decode_op),
            "S_peak_bytes_Python_allocations_N_only_curvature": peak_python_bytes(classify_op),
            "T_first_answer_from_N_alone": None, "T_amortized_unknown_factor_retrieval": None})
    return {
        "schema_version": 1,
        "evidence_kind": "Measured conditional codec and classifier observations on a fixed public cohort",
        "created_utc": datetime.now(timezone.utc).isoformat(), "environment": environment(),
        "timing_method": {"clock": "time.perf_counter_ns", "certificate_repetitions": 3,
            "other_repetitions": 101, "statistic": "median", "clock_overhead_subtracted": False,
            "memory_run_separate_from_timing": True},
        "memory_method": "tracemalloc peak new Python allocations during one operation; excludes preallocated inputs, interpreter RSS and shared libraries",
        "accounting": {
            "T_build": "Construction of public known factors, not an N-only retrieval index.",
            "T_setup": "Certificate verification and prefix encoding from known factors; component medians are separate.",
            "T_online": "Conditional recovery with a supplied certified prefix, or the separate N-only curvature observable.",
            "T_verify": "Separate exact multiplication of the known/recovered pair; decoding also checks division remainder.",
            "S_index": "No lookup table; the supplied prefix is additional information and its payload is charged.",
            "first_answer": "Unresolved from N alone: no selected-prefix evaluator is provided.",
            "amortized": "No unknown-factor throughput claim; repeated timing uses available fixture data."},
        "observations": observations,
        "scope": {"unknown_factor_retrieval_performed": False,
                  "secure_key_generation_claimed": False, "observed_times_are_universal_guarantees": False}}


def load_json(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def save_json(name: str, content: dict) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / name).write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="reconstruct fixed fixtures and exact evidence")
    mode.add_argument("--check", action="store_true", help="verify packaged evidence (default)")
    mode.add_argument("--benchmark", action="store_true", help="measure conditional operations")
    args = parser.parse_args()
    if args.write:
        fixtures, generation = build_fixtures()
        exact = exact_checks(fixtures)
        save_json("large-fixtures.json", fixtures)
        save_json("large-generation-observations.json", generation)
        save_json("large-exact-checks.json", exact)
        status = "written"
    else:
        fixtures = load_json("large-fixtures.json")
        exact = exact_checks(fixtures)
        require(exact == load_json("large-exact-checks.json"), "Saved exact evidence differs.")
        status = "passed"
        if args.benchmark:
            path = DATA / "large-generation-observations.json"
            generation = load_json(path.name) if path.exists() else None
            save_json("large-benchmark-observations.json", benchmarks(fixtures, generation))
            status = "benchmarked"
    print(json.dumps({"status": status, "known_products": exact["cohort_size"],
        "prime_certificates": exact["certified_prime_factors"],
        "maximum_product_bits": exact["maximum_N_bits"],
        "unknown_factor_retrieval_performed": False}, indent=2))


if __name__ == "__main__":
    main()
