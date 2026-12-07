"""Verify frozen source hashes, raw records, and publication aggregates.

Public byline: Dom the Developer.
No unknown-factor search or external target is part of this verifier.
"""

from __future__ import annotations

import hashlib
import json
from math import gcd
from pathlib import Path
import statistics

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "experiments"


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def check_source(name, digest):
    assert hashlib.sha256((ROOT / "code" / name).read_bytes()).hexdigest() == digest


def main():
    inverse = read("inverse_summary.json")
    raw_inverse = read("inverse_results.json")
    small = read("small_inverse_audit.json")
    route = read("depth_comparison_summary.json")
    raw_route = read("depth_comparison_results.json")
    extension = read("multiplier_extension_results.json")
    check_source("benchmark_inverse_tent.py", inverse["source_sha256"])
    assert raw_inverse["source_sha256"] == inverse["source_sha256"]
    for name, digest in small["source_sha256"].items():
        check_source(name, digest)
    check_source("validate_depth_comparisons.py", route["source_sha256"])
    assert raw_route["source_sha256"] == route["source_sha256"]
    check_source("check_multiplier_extension.py", extension["source_sha256"])
    assert inverse["all_checks_passed"] and small["all_passed"]
    assert route["all_identity_checks_passed"] and extension["all_checks_passed"]

    for row in inverse["summary"]:
        selected = [
            case for case in raw_inverse["cases"]
            if case["bits"] == row["bits"] and case["depth_label"] == row["depth_label"]
        ]
        assert len(selected) == 3
        times = [statistics.median(case["inverse_call_ns"]) / 1e6 for case in selected]
        assert row["median_of_case_medians_ms"] == statistics.median(times)
        assert row["minimum_case_median_ms"] == min(times)
        assert row["maximum_case_median_ms"] == max(times)
    assert len(raw_inverse["cases"]) == 18

    records = raw_route["known_pair_records"]
    assert len(records) == 276
    baseline_successes = 0
    unequal_orders = 0
    for record in records:
        p, q, n = record["p"], record["q"], record["N"]
        assert n == p * q and 1 < n < 10000
        first = None
        for signature in record["gap_signatures"]:
            depth = signature["gap"]
            minus, plus = gcd((1 << depth) - 1, n), gcd((1 << depth) + 1, n)
            assert signature["gcd_minus"] == minus
            assert signature["gcd_plus"] == plus
            if first is None and any(1 < value < n for value in (minus, plus)):
                first = depth
        assert first == record["first_separating_gap_at_most_32"]
        baseline_successes += first is not None
        rp, rq = record["order_base_2_p"], record["order_base_2_q"]
        expected = None if rp == rq else min(rp // gcd(rp, 2), rq // gcd(rq, 2))
        followup = record["first_gap_followup"]
        assert followup["predicted_first_separating_gap"] == expected
        assert followup["observed_first_gap_through_fixed_bound_96"] == expected
        unequal_orders += rp != rq
    assert baseline_successes == 269 and unequal_orders == 275
    assert route["counts"]["small_pair_separations_by_gap_32"] == baseline_successes
    assert route["first_gap_followup"]["counts"]["unequal_order_pairs"] == unequal_orders

    macros = {
        "RoutePairs": len(records),
        "RouteSuccess": baseline_successes,
        "RouteBudget": route["max_gap"],
        "ForwardDepthChecks": route["counts"]["forward_unordered_pair_checks"],
        "InverseDepthChecks": route["counts"]["inverse_unordered_pair_checks"],
        "GridCases": route["counts"]["small_complete_grid_inverse_output_cases"],
        "FirstGapChecks": route["first_gap_followup"]["counts"]["known_pair_first_gap_comparisons"],
    }
    metric_text = "\n".join(
        "\\newcommand{\\" + name + "}{" + f"{count:,}".replace(",", "\\,") + "}"
        for name, count in macros.items()
    ) + "\n"
    assert (DATA / "metrics.tex").read_text() == metric_text
    report = {
        "author_label": "Dom the Developer",
        "source_hashes_verified": True,
        "raw_inverse_aggregates_verified": True,
        "route_records_checked": len(records),
        "original_gap_budget": 32,
        "original_budget_separations": baseline_successes,
        "unequal_order_first_gap_matches": unequal_orders,
        "equal_order_obstructions": 1,
        "generalized_inverse_cases": (
            extension["counts"]["odd_multiplier_output_cases"]
            + extension["counts"]["even_multiplier_output_cases"]
        ),
        "affine_identity_checks": extension["counts"]["affine_signed_checks"],
        "all_checks_passed": True,
        "scope": "Arithmetic and bounded validation; no unknown cryptographic factor recovery",
    }
    (DATA / "publication_verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
