"""Verify the frozen final audit; accepts no target or search parameters.

Public byline: Dom the Developer.
Large p,q values are supplied generation witnesses, never recovered factors.
Checks recorded arithmetic and bounded small enumerations, not new timings,
primality certificates, or a universal factorization claim.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction
import hashlib
import json
from math import gcd, isclose, isqrt, lcm
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "experiments"
DRIVER_SHA256 = "4e9a2e16b058dabdc5354e955cf929fddb8f99cb104c3b12b58351fb4d55fe38"
PROTOCOL_SHA256 = "6bfc571f8fe84e16897e3aa28312af217447fa3a9b931def1ccdb9691d850591"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def folded(m, a, n):
    residue = m * a % (2 * n)
    return min(residue, 2 * n - residue)


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def order_two(p):
    value = 1
    for k in range(1, p):
        value = 2 * value % p
        if value == 1:
            return k
    raise AssertionError("invalid small prime label")


def check_small():
    data = load("fold_selection_checks.json")
    assert [r["N"] for r in data["checks"]] == [35, 77, 143, 323, 2047, 10403]
    grid_points = depth_checks = residue_candidates = 0
    for row in data["checks"]:
        p, q, n = row["p"], row["q"], row["N"]
        assert small_prime(p) and small_prime(q) and p != q and p * q == n
        phi, factor_sum = (p - 1) * (q - 1), p + q
        unit_count = all_count = 0
        for residue in range(n):
            h, dm, dp = gcd(residue, n), gcd(residue - 1, n), gcd(residue + 1, n)
            signed_success = any(1 < d < n for d in (dm, dp))
            unit_count += h == 1 and signed_success
            all_count += signed_success or 1 < h < n
        assert row["units"] == phi
        assert unit_count == row["unit_success_count"] == 2 * factor_sum - 10
        assert all_count == row["all_success_count"] == 3 * factor_sum - 12
        assert row["unit_success_fraction"] == unit_count / phi
        residue_candidates += n
        rp, rq = order_two(p), order_two(q)
        period = lcm(rp, rq)
        assert row["orders"] == [rp, rq] and row["depth_period"] == period
        value = 1
        successes = 0
        for _ in range(period):
            value = value * 2 % n
            successes += any(1 < d < n for d in (gcd(value - 1, n), gcd(value + 1, n)))
        a, c = rp // gcd(rp, 2), rq // gcd(rq, 2)
        v2p, v2q = (rp & -rp).bit_length() - 1, (rq & -rq).bit_length() - 1
        eta = int(v2p != v2q)
        probability = Fraction(1, a) + Fraction(1, c) - Fraction(4 - eta, 2 * lcm(a, c))
        assert successes == row["depth_success_count"]
        assert Fraction(successes, period) == probability == Fraction(*row["depth_probability_formula"])
        assert (successes == 0) == (rp == rq)
        depth_checks += period
        if "aggregate" not in row:
            continue
        actual = row["aggregate"]
        all_displacements = unit_displacements = fixed_squares = shifted_gcd_squares = 0
        for m in range(1, 2 * n, 2):
            h, dm, dp = gcd(m, n), gcd(m - 1, n), gcd(m + 1, n)
            outputs = [folded(m, a0, n) for a0 in range(n + 1)]
            displacement = sum(abs(value - a0) for a0, value in enumerate(outputs))
            fixed = sum(value == a0 for a0, value in enumerate(outputs))
            numerator = 2 * n * n + 1 + h * h - 2 * dm * dm - 2 * dp * dp
            assert numerator % 6 == 0 and displacement == numerator // 6
            assert fixed == dm + dp
            all_displacements += displacement
            if h == 1:
                unit_displacements += displacement
                fixed_squares += fixed * fixed
                shifted_gcd_squares += dm * dm
            grid_points += n + 1
        g2 = sum(gcd(a0, n) ** 2 for a0 in range(1, n + 1))
        assert g2 == n * n + 3 * n + 1 + (n - 1) * factor_sum - factor_sum ** 2
        assert g2 == actual["gcd_square_sum"]
        assert all_displacements == actual["global_displacement_sum"] == (2 * n ** 3 + n - 3 * g2) // 6
        assert unit_displacements == actual["unit_displacement_sum"]
        mean = Fraction(unit_displacements, phi)
        assert mean == Fraction(n * n - 2 * n - 4 * factor_sum - 7, 3)
        assert float(mean) == actual["unit_displacement_mean"]
        assert fixed_squares == actual["unit_fixed_count_square_sum"]
        assert Fraction(fixed_squares, phi) == 2 * n + 4 * factor_sum + 26
        assert 3 * mean + Fraction(fixed_squares, phi) == n * n + 19
        assert Fraction(shifted_gcd_squares, phi) == (p + 2) * (q + 2)
        assert Fraction(n * n - 2 * n - 7 - 3 * mean, 4) == factor_sum
        assert actual["grid_points"] == n * (n + 1)
        assert row["all_checks_passed"]
    assert grid_points == data["grid_points"] == 27858
    assert depth_checks == data["total_depth_residue_checks"] == 5285
    assert residue_candidates == data["total_residue_candidates"] == 13028
    return {"small_products": 6, "small_grid_points": grid_points,
            "small_depth_residue_checks": depth_checks, "small_residue_candidates": residue_candidates}


def check_large():
    data = load("rsa2048_fold_results.json")
    protocol = load("final_protocol.json")
    summary, evaluation = data["summary"], data["evaluation"]
    assert protocol == data["protocol"]
    assert digest(DATA / "final_protocol.json") == summary["protocol_sha256"] == PROTOCOL_SHA256
    assert digest(ROOT / "code/disposable-rsa2048/run_experiment.py") == DRIVER_SHA256
    assert protocol["sample_count"] == 10 and protocol["repeats_per_implementation"] == 3
    assert protocol["predeclared_before_generation"]
    schedule = protocol["schedule"]
    assert len(schedule) == 18
    assert [int(x["k"]) for x in schedule[:6]] == [1024, 2048, 4096, 8192, 65536, 1000000]
    assert [int(x["k"]) for x in schedule[6:]] == [(1 << j) + sign for j in [32, 64, 128, 512, 1024, 2048] for sign in [-1, 1]]
    assert len(data["fixtures"]) == len(evaluation["records"]) == 10
    witnesses_seen = set()
    statuses = Counter()
    residue_checks = inverse_checks = successes = 0
    for witness, record in zip(data["fixtures"], evaluation["records"]):
        n, p, q = (int(witness[k]) for k in ("n", "p", "q"))
        assert n.bit_length() == 2048 and p.bit_length() == q.bit_length() == 1024
        assert p < q and p * q == n and len({p, q} - witnesses_seen) == 2
        witnesses_seen.update((p, q))
        assert min(p * p, q * q) >= 1 << 2047 and q - p > 1 << 924
        assert gcd(65537, p - 1) == gcd(65537, q - 1) == 1
        assert all(witness["checks"].values())
        assert witness["prime_gap_bits"] == (q - p).bit_length()
        fingerprint = hashlib.sha256(n.to_bytes(256, "big")).hexdigest()
        assert fingerprint == witness["sha256_n_unsigned_big_endian"] == record["sha256"]
        assert witness["id"] == record["id"] and record["n"] == witness["n"]
        assert len(record["results"]) == 18 and record["all_implementations_identical"]
        for implementation in ("baseline", "shared"):
            samples = record["timings_seconds"][implementation]
            assert len(samples) == 3 and min(samples) >= 0
            assert median(samples) == record[f"median_{implementation}_seconds"]
        this_success = False
        for item, result in zip(schedule, record["results"]):
            k, residue = int(item["k"]), int(result["residue"])
            assert result["depth"] == item["label"] and 0 <= residue < n
            # These independent checks use the supplied generation witnesses.
            assert residue % p == pow(2, k, p) and residue % q == pow(2, k, q)
            dm, dp = gcd(residue - 1, n), gcd(residue + 1, n)
            assert (dm, dp) == (int(result["d_minus"]), int(result["d_plus"]))
            numerator = 4 * n * n + 6 * n + 4 - dm * dm - dp * dp
            assert numerator % 12 == 0 and numerator // 12 == int(result["displacement"])
            signal = dm * dm + dp * dp
            assert signal - 2 == int(result["integer_signal"])
            status = "zero_signal" if signal == 2 else "trivial_collapse" if signal == n * n + 1 else "proper_divisor"
            assert status == result["status"]
            proper = any(1 < d < n for d in (dm, dp))
            assert proper == (status == "proper_divisor")
            for d in (dm, dp):
                if 1 < d < n:
                    assert d in (p, q) and n % d == 0
            this_success |= proper
            statuses[status] += 1
            residue_checks += 1
        successes += this_success
        k = (1 << 2048) + 1
        power = pow(2, k, 2 * n)
        inverse_multiplier = pow((n + 1) // 2, k, n)
        for a in (2, n // 3, n // 2, n - 2):
            output = folded(power, a, n)
            u = inverse_multiplier * output % n
            assert a in (u, n - u) and gcd(output, n) == gcd(a, n) == 1
            inverse_checks += 1
    assert len(witnesses_seen) == 20
    assert successes == summary["factor_recovery_count"] == 0
    assert dict(statuses) == {"zero_signal": 180}
    assert summary["status_counts"] == {"zero_signal": 180, "trivial_collapse": 0, "proper_divisor": 0}
    assert residue_checks == summary["independent_residue_checks"] == 180
    assert inverse_checks == summary["forward_inverse_checks"] == 40
    assert summary["sample_count"] == 10 and summary["unique_n_depth_pairs"] == 180
    assert summary["repeated_evaluations_including_both_implementations"] == 1080
    assert summary["first_success_time"] is None
    baseline = sum(r["median_baseline_seconds"] for r in evaluation["records"])
    shared = sum(r["median_shared_seconds"] for r in evaluation["records"])
    assert baseline == summary["T_online_baseline_sum_of_per_case_medians_seconds"]
    assert shared == summary["T_online_shared_sum_of_per_case_medians_seconds"]
    assert baseline / shared == summary["measured_speedup_ratio"]
    all_samples = sum(sum(r["timings_seconds"][kind]) for r in evaluation["records"] for kind in ("baseline", "shared"))
    assert isclose(all_samples, evaluation["total_online_seconds_all_repeats"], rel_tol=1e-12)
    assert evaluation["total_online_seconds_all_repeats"] == summary["T_online_all_repeats_seconds"]
    assert sum(f["generation_seconds"] for f in data["fixtures"]) == summary["fixture_generation_seconds"]
    assert sum(f["validation_seconds"] for f in data["fixtures"]) == summary["fixture_prime_validation_seconds"]
    assert summary["T_setup_seconds"] == evaluation["setup_seconds"]
    assert summary["S_peak_evaluator_process_rss_bytes"] == evaluation["peak_rss_bytes"]
    assert summary["T_build_seconds"] == summary["S_index_bytes"] == 0
    assert evaluation["positive_control"] == {"N": 35, "k": 6, "d_minus": 7, "d_plus": 5, "passed": True}
    assert (gcd(pow(2, 6, 35) - 1, 35), gcd(pow(2, 6, 35) + 1, 35)) == (7, 5)
    return {"disposable_moduli": 10, "saved_residues_verified": residue_checks,
            "saved_schedule_factor_recoveries": successes, "forward_inverse_checks": inverse_checks,
            "baseline_sum_of_medians_seconds": baseline, "shared_sum_of_medians_seconds": shared,
            "evaluation_speedup_ratio": baseline / shared,
            "prime_validation_scope": "Recorded probable-prime checks retained; not repeated or converted into certificates."}


def main():
    report = {"author_label": "Dom the Developer", **check_small(), **check_large(),
              "source_sha256": {"code/disposable-rsa2048/run_experiment.py": DRIVER_SHA256},
              "data_sha256": {name: digest(DATA / name) for name in (
                  "final_protocol.json", "fold_selection_checks.json", "rsa2048_fold_results.json")},
              "all_checks_passed": True,
              "scope": "Reverification of frozen supplied-witness data and bounded small grids; no new factor search or new timing benchmark."}
    (DATA / "final_publication_verification.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
