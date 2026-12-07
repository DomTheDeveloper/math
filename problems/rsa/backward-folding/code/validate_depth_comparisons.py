"""Bounded classroom validation of exact folding identities.

Public byline: Dom the Developer.
Only the explicit known prime pairs below are processed, with N < 10000.
This is a mathematical identity checker, not an arbitrary-size factor solver.
"""

from __future__ import annotations

import hashlib
import itertools
import json
from math import gcd, isqrt
from pathlib import Path
from time import perf_counter_ns

AUTHOR = "Dom the Developer"
BOUND = 10000
MAX_GAP = 32
MAX_DEPTH = MAX_GAP + 1
FOLLOWUP_GAP_BOUND = 96
ODD_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
    43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)


def small_prime(n: int) -> bool:
    assert 0 <= n < BOUND
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def known_order(prime: int) -> int:
    assert prime in ODD_PRIMES
    residue = 1
    for exponent in range(1, prime):
        residue = 2 * residue % prime
        if residue == 1:
            return exponent
    raise AssertionError("No multiplicative order found for a stated prime")


def recurrence(seed: int, n: int, steps: int) -> list[int]:
    assert 1 < n < BOUND and n % 2 and 0 <= seed <= n
    values = []
    value = seed
    for _ in range(steps):
        value = 2 * min(value, n - value)
        values.append(value)
    return values


def inverse_pair(target: int, n: int, depth: int) -> tuple[int, int]:
    assert 1 < n < BOUND and n % 2 and depth >= 1
    assert 0 <= target < n and target % 2 == 0
    u = pow((n + 1) // 2, depth, n) * target % n
    return tuple(sorted((u, n - u)))


def main() -> None:
    started = perf_counter_ns()
    assert all(small_prime(p) for p in ODD_PRIMES)
    orders = {p: known_order(p) for p in ODD_PRIMES}
    counts = {
        "known_prime_pairs": 0,
        "small_complete_grid_forward_points": 0,
        "small_complete_grid_inverse_output_cases": 0,
        "small_complete_grid_collision_buckets": 0,
        "small_complete_grid_gcd_checks": 0,
        "forward_seed_depth_values": 0,
        "forward_signed_difference_checks": 0,
        "forward_signed_sum_checks": 0,
        "forward_unordered_pair_checks": 0,
        "inverse_target_depth_values": 0,
        "inverse_signed_difference_checks": 0,
        "inverse_signed_sum_checks": 0,
        "inverse_unordered_pair_checks": 0,
        "same_depth_inverse_pair_checks": 0,
        "bounded_gap_separation_checks": 0,
        "small_pair_separations_by_gap_32": 0,
    }
    followup_counts = {
        "known_pair_first_gap_comparisons": 0,
        "fixed_bound_gap_probes": 0,
        "unequal_order_pairs": 0,
        "equal_order_pairs": 0,
        "unequal_order_first_gap_predictions_matched": 0,
        "equal_order_pairs_without_separation_through_bound": 0,
    }
    records = []
    for p, q in itertools.combinations(ODD_PRIMES, 2):
        n = p * q
        assert n < BOUND
        counts["known_prime_pairs"] += 1

        # Complete inverse/collision sets are checked against literal recurrence.
        if n <= 221:
            values = list(range(n + 1))
            for depth in range(1, 17):
                values = [2 * min(value, n - value) for value in values]
                buckets = {}
                for seed, target in enumerate(values):
                    buckets.setdefault(target, []).append(seed)
                    counts["small_complete_grid_forward_points"] += 1
                    assert gcd(seed, n) == gcd(target, n)
                    counts["small_complete_grid_gcd_checks"] += 1
                assert set(buckets) == set(range(0, n, 2))
                for target, actual_preimages in buckets.items():
                    pair = inverse_pair(target, n, depth)
                    assert list(pair) == actual_preimages
                    assert pair[0] + pair[1] == n
                    assert pair[0] % 2 != pair[1] % 2
                    counts["small_complete_grid_inverse_output_cases"] += 1
                    counts["small_complete_grid_collision_buckets"] += 1

        # These seed choices include unit, nonunit, and endpoint cases.
        for seed in (0, 1, 2, p, q, n - 1, n):
            g = gcd(seed, n)
            modulus = n // g
            values = recurrence(seed, n, MAX_DEPTH)
            signs = []
            for depth, value in enumerate(values, start=1):
                residue = pow(2, depth, 2 * n) * seed % (2 * n)
                sign = 1 if residue < n else -1
                assert value == n - abs(n - residue)
                assert (value - sign * pow(2, depth, n) * seed) % n == 0
                assert gcd(value, n) == g
                signs.append(sign)
                counts["forward_seed_depth_values"] += 1
            for i, j in itertools.combinations(range(MAX_DEPTH), 2):
                gap = j - i
                sign_product = signs[i] * signs[j]
                observed_difference = gcd(values[j] - values[i], n)
                observed_sum = gcd(values[j] + values[i], n)
                assert observed_difference == g * gcd((1 << gap) - sign_product, modulus)
                assert observed_sum == g * gcd((1 << gap) + sign_product, modulus)
                assert sorted((observed_difference, observed_sum)) == sorted((
                    g * gcd((1 << gap) - 1, modulus),
                    g * gcd((1 << gap) + 1, modulus),
                ))
                counts["forward_signed_difference_checks"] += 1
                counts["forward_signed_sum_checks"] += 1
                counts["forward_unordered_pair_checks"] += 1

        # Fix an attainable target and consistently choose the even inverse.
        # Its reflection signs may change from one depth to another.
        for target in (0, 2, 2 * p, 2 * q, n - 1):
            g = gcd(target, n)
            modulus = n // g
            values = []
            signs = []
            for depth in range(1, MAX_DEPTH + 1):
                u = pow((n + 1) // 2, depth, n) * target % n
                sign = 1 if u % 2 == 0 else -1
                value = u if sign == 1 else n - u
                pair = inverse_pair(target, n, depth)
                assert value in pair and value % 2 == 0
                assert gcd(value, n) == g
                assert gcd(pair[0] + pair[1], n) == n
                assert gcd(pair[0] - pair[1], n) == g
                values.append(value)
                signs.append(sign)
                counts["inverse_target_depth_values"] += 1
                counts["same_depth_inverse_pair_checks"] += 1
            for i, j in itertools.combinations(range(MAX_DEPTH), 2):
                gap = j - i
                sign_product = signs[i] * signs[j]
                observed_difference = gcd(values[j] - values[i], n)
                observed_sum = gcd(values[j] + values[i], n)
                assert observed_difference == g * gcd((1 << gap) - sign_product, modulus)
                assert observed_sum == g * gcd((1 << gap) + sign_product, modulus)
                assert sorted((observed_difference, observed_sum)) == sorted((
                    g * gcd((1 << gap) - 1, modulus),
                    g * gcd((1 << gap) + 1, modulus),
                ))
                counts["inverse_signed_difference_checks"] += 1
                counts["inverse_signed_sum_checks"] += 1
                counts["inverse_unordered_pair_checks"] += 1

        first_gap = None
        signature = []
        for gap in range(1, MAX_GAP + 1):
            minus = gcd((1 << gap) - 1, n)
            plus = gcd((1 << gap) + 1, n)
            separated = any(1 < value < n for value in (minus, plus))
            if separated and first_gap is None:
                first_gap = gap
            signature.append({"gap": gap, "gcd_minus": minus, "gcd_plus": plus})
            counts["bounded_gap_separation_checks"] += 1
        if first_gap is not None:
            counts["small_pair_separations_by_gap_32"] += 1
        p_first_signed = orders[p] // gcd(orders[p], 2)
        q_first_signed = orders[q] // gcd(orders[q], 2)
        predicted_first = (
            None if orders[p] == orders[q]
            else min(p_first_signed, q_first_signed)
        )
        observed_followup_first = None
        for gap in range(1, FOLLOWUP_GAP_BOUND + 1):
            minus = gcd((1 << gap) - 1, n)
            plus = gcd((1 << gap) + 1, n)
            if observed_followup_first is None and any(
                1 < value < n for value in (minus, plus)
            ):
                observed_followup_first = gap
            followup_counts["fixed_bound_gap_probes"] += 1
        assert observed_followup_first == predicted_first
        followup_counts["known_pair_first_gap_comparisons"] += 1
        if orders[p] == orders[q]:
            followup_counts["equal_order_pairs"] += 1
            followup_counts["equal_order_pairs_without_separation_through_bound"] += 1
        else:
            followup_counts["unequal_order_pairs"] += 1
            followup_counts["unequal_order_first_gap_predictions_matched"] += 1
        records.append({
            "p": p, "q": q, "N": n,
            "order_base_2_p": orders[p],
            "order_base_2_q": orders[q],
            "first_separating_gap_at_most_32": first_gap,
            "equal_order_all_depth_obstruction": orders[p] == orders[q],
            "gap_signatures": signature,
            "first_gap_followup": {
                "first_signed_exponent_p": p_first_signed,
                "first_signed_exponent_q": q_first_signed,
                "predicted_first_separating_gap": predicted_first,
                "observed_first_gap_through_fixed_bound_96": observed_followup_first,
                "matches_prediction": True,
                "scope": "Prediction uses known small prime labels only for analysis; the gcd probes use N and a gap.",
            },
        })

    examples = []
    for n in (35, 77):
        values = recurrence(1, n, 4)
        assert gcd(values[0], n) == gcd(values[3], n) == 1
        examples.append({
            "N": n, "seed": 1, "depth_i": 1, "depth_j": 4,
            "fold_i": values[0], "fold_j": values[3],
            "gcd_each_fold": 1,
            "difference_gcd": gcd(values[3] - values[0], n),
            "sum_gcd": gcd(values[3] + values[0], n),
        })
    n = 2047
    assert n == 23 * 89
    assert small_prime(11) and small_prime(23) and small_prime(89)
    assert pow(2, 11, 23) == pow(2, 11, 89) == 1
    assert pow(2, 1, 23) != 1 and pow(2, 1, 89) != 1
    assert orders[23] == orders[89] == 11
    obstruction = {
        "N": n, "known_prime_factors": [23, 89],
        "order": 11, "order_is_prime": True,
        "pow_2_order_remainders": [pow(2, 11, p) for p in (23, 89)],
        "pow_2_one_remainders": [pow(2, 1, p) for p in (23, 89)],
        "minus_gcd_for_every_positive_gap": "2047 if gap is divisible by 11; 1 otherwise",
        "plus_gcd_for_every_positive_gap": "1",
        "scope": "All same-seed pairwise forward/inverse sums and differences, with coprime seed/target. Other operations or bases are not excluded.",
    }
    canonical_u = pow((n + 1) // 2, 4, n) * 2 % n
    assert canonical_u == 256 and gcd(canonical_u, n) == 1
    assert gcd(canonical_u - 3, n) == gcd(2 - 3 * (1 << 4), n) == 23
    assert gcd(3, n) == 1 and gcd(pow(3, 11, n) - 1, n) == 23
    fixed_escape_examples = {
        "scope": "Two fixed classroom checks at known N=2047, not general target-selection algorithms.",
        "affine_shift": {
            "N": n, "target": 2, "depth": 4,
            "canonical_inverse_numerator": canonical_u,
            "shift": -3, "shifted_value": canonical_u - 3,
            "gcd_before_shift": 1, "gcd_after_shift": 23,
            "equivalent_unfolded_integer": 2 - 3 * (1 << 4),
            "equivalent_unfolded_gcd": 23,
        },
        "changed_base": {
            "N": n, "base": 3, "gap": 11,
            "power_mod_N": pow(3, 11, n),
            "gcd_power_minus_one": 23,
            "prime_remainders": {
                "23": pow(3, 11, 23),
                "89": pow(3, 11, 89),
            },
        },
    }

    result = {
        "author_label": AUTHOR,
        "scope": "Bounded classroom-sized identity validation, not large-modulus factor recovery",
        "N_strict_upper_bound": BOUND,
        "explicit_known_primes": list(ODD_PRIMES),
        "max_gap": MAX_GAP,
        "max_depth": MAX_DEPTH,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "counts": counts,
        "all_identity_checks_passed": True,
        "observed_small_success_examples": examples,
        "universal_obstruction_certificate": obstruction,
        "first_gap_followup": {
            "fixed_probe_bound": FOLLOWUP_GAP_BOUND,
            "formula": "min(r_p/gcd(r_p,2), r_q/gcd(r_q,2)) when r_p!=r_q; no separating gap when equal",
            "counts": followup_counts,
            "scope": "Separate follow-up; exact orders are computed from known small prime labels for validation only.",
        },
        "fixed_escape_examples": fixed_escape_examples,
        "bounded_nonseparating_pairs": [
            {"N": row["N"], "p": row["p"], "q": row["q"],
             "orders": [row["order_base_2_p"], row["order_base_2_q"]],
             "all_depth_obstruction": row["equal_order_all_depth_obstruction"],
             "predicted_first_gap": row["first_gap_followup"]["predicted_first_separating_gap"],
             "observed_first_gap_through_96": row["first_gap_followup"]["observed_first_gap_through_fixed_bound_96"]}
            for row in records if row["first_separating_gap_at_most_32"] is None
        ],
        "elapsed_ns": perf_counter_ns() - started,
    }
    root = Path(__file__).resolve().parent
    (root / "depth_comparison_summary.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    (root / "depth_comparison_results.json").write_text(
        json.dumps({**result, "known_pair_records": records}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
