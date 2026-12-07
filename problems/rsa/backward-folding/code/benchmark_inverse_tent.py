"""Bounded exact inverse-tent audit; no factor-recovery task or cryptographic target.

Public byline: Dom the Developer.
These intermediate files are for the parent agent to review and persist.
"""

from __future__ import annotations

import csv
from datetime import datetime, timezone
import hashlib
import json
from math import gcd
from pathlib import Path
import platform
import statistics
import sys
from time import perf_counter_ns


def inverse_tent_grid(target: int, denominator: int, depth: int) -> tuple[int, int]:
    """All fixed-grid preimages for an odd positive denominator, depth >= 1."""
    for name, value in (("target", target), ("denominator", denominator), ("depth", depth)):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer")
    if denominator < 1 or denominator % 2 == 0:
        raise ValueError("denominator must be positive and odd")
    if depth < 1:
        raise ValueError("depth must be positive")
    if target < 0 or target >= denominator or target % 2:
        raise ValueError("target must be even and satisfy 0 <= target < denominator")
    half_inverse = (denominator + 1) // 2
    residue = (pow(half_inverse, depth, denominator) * target) % denominator
    partner = denominator - residue
    return (residue, partner) if residue < partner else (partner, residue)


def forward_tent_grid(numerator: int, denominator: int, depth: int) -> int:
    """Separate forward formula, using modulus 2N and base 2."""
    residue = (pow(2, depth, 2 * denominator) * numerator) % (2 * denominator)
    return denominator - abs(denominator - residue)


def make_fixture(bits: int, index: int) -> tuple[int, str]:
    label = f"Dom the Developer / exact inverse tent / {bits} bits / fixture {index} / v1"
    raw = hashlib.shake_256(label.encode("utf-8")).digest((bits + 7) // 8)
    value = int.from_bytes(raw, "big") & ((1 << bits) - 1)
    value |= (1 << (bits - 1)) | 1
    assert value.bit_length() == bits and value % 2 == 1
    return value, label


def main() -> None:
    root = Path(__file__).resolve().parent
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    cases = []
    counts = {
        "denominators": 0,
        "benchmark_cases": 0,
        "timed_inverse_calls": 0,
        "repeated_result_comparisons": 0,
        "forward_preimage_checks": 0,
        "gcd_invariance_checks": 0,
        "sum_checks": 0,
        "opposite_parity_checks": 0,
        "range_checks": 0,
    }
    whole_start = perf_counter_ns()
    for bits in (2048, 4096, 8192):
        for fixture_index in range(3):
            setup_start = perf_counter_ns()
            denominator, seed_label = make_fixture(bits, fixture_index)
            setup_ns = perf_counter_ns() - setup_start
            counts["denominators"] += 1
            for depth_label, depth in (("10^12", 10**12), ("2^b+1", (1 << bits) + 1)):
                target = 2
                timings = []
                pairs = []
                for _ in range(3):
                    call_start = perf_counter_ns()
                    pair = inverse_tent_grid(target, denominator, depth)
                    timings.append(perf_counter_ns() - call_start)
                    pairs.append(pair)
                    counts["timed_inverse_calls"] += 1
                for pair in pairs[1:]:
                    assert pair == pairs[0]
                    counts["repeated_result_comparisons"] += 1
                left, right = pairs[0]
                verify_start = perf_counter_ns()
                assert left + right == denominator
                counts["sum_checks"] += 1
                assert left % 2 != right % 2
                counts["opposite_parity_checks"] += 1
                for numerator in (left, right):
                    assert 0 <= numerator <= denominator
                    counts["range_checks"] += 1
                    assert forward_tent_grid(numerator, denominator, depth) == target
                    counts["forward_preimage_checks"] += 1
                    assert gcd(numerator, denominator) == gcd(target, denominator) == 1
                    counts["gcd_invariance_checks"] += 1
                verification_ns = perf_counter_ns() - verify_start
                cases.append({
                    "bits": bits,
                    "fixture_index": fixture_index,
                    "fixture_seed_utf8": seed_label,
                    "denominator_hex": hex(denominator),
                    "depth_label": depth_label,
                    "depth_hex": hex(depth),
                    "depth_bits": depth.bit_length(),
                    "target_numerator_hex": hex(target),
                    "preimage_numerators_hex": [hex(left), hex(right)],
                    "gcd_target_and_each_preimage": 1,
                    "input_setup_ns": setup_ns,
                    "inverse_call_ns": timings,
                    "median_inverse_ns": statistics.median(timings),
                    "verification_ns": verification_ns,
                    "all_checks_passed": True,
                })
                counts["benchmark_cases"] += 1
    total_ns = perf_counter_ns() - whole_start
    summaries = []
    for bits in (2048, 4096, 8192):
        for depth_label in ("10^12", "2^b+1"):
            selected = [case for case in cases if case["bits"] == bits and case["depth_label"] == depth_label]
            medians_ms = [case["median_inverse_ns"] / 1_000_000 for case in selected]
            summaries.append({
                "bits": bits,
                "depth_label": depth_label,
                "fixture_count": len(selected),
                "repetitions_per_case": 3,
                "median_of_case_medians_ms": statistics.median(medians_ms),
                "minimum_case_median_ms": min(medians_ms),
                "maximum_case_median_ms": max(medians_ms),
            })
    metadata = {
        "author_label": "Dom the Developer",
        "scope": "Exact inverse tent-fold arithmetic on arbitrary odd denominators. No unknown factor recovery; no RSA target; no primality claim for fixtures.",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "runtime": {"implementation": platform.python_implementation(), "python_version": platform.python_version(), "platform_machine": platform.machine(), "pointer_bits": 64 if sys.maxsize > 2**32 else 32},
        "source_sha256": source_hash,
        "benchmark_clock": "time.perf_counter_ns",
        "measurement_definition": "Each online call includes validation, computing (N+1)//2, modular exponentiation, multiplication/reduction, and sorting the two preimages. SHAKE fixture setup and forward/gcd verification are timed separately.",
        "input_target_rule": "A=2, which is coprime to every odd denominator.",
        "counts": counts,
        "summary": summaries,
        "total_audit_ns": total_ns,
        "all_checks_passed": True,
    }
    (root / "inverse_results.json").write_text(json.dumps({**metadata, "cases": cases}, indent=2) + "\n", encoding="utf-8")
    (root / "inverse_summary.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    with (root / "inverse_timings.csv").open("w", newline="", encoding="utf-8") as handle:
        fields = ["bits", "fixture_index", "depth_label", "depth_bits", "input_setup_ns", "call_1_ns", "call_2_ns", "call_3_ns", "median_inverse_ns", "verification_ns"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for case in cases:
            row = {key: case[key] for key in fields if key in case}
            row.update({f"call_{i+1}_ns": value for i, value in enumerate(case["inverse_call_ns"])})
            writer.writerow(row)
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
