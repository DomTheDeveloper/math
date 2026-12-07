"""Independent finite-grid checks of the exact inverse tent map.

Public byline: Dom the Developer.
The reference is the literal integer recurrence, not modular exponentiation.
This program tests folding arithmetic; it does not search for unknown factors.
"""

from __future__ import annotations

import hashlib
import json
from math import gcd
from pathlib import Path

from benchmark_inverse_tent import inverse_tent_grid


def main() -> None:
    root = Path(__file__).resolve().parent
    counts = {
        "forward_grid_points": 0,
        "attainable_output_cases": 0,
        "unattainable_output_cases": 0,
        "inverse_gcd_checks": 0,
        "parity_pair_checks": 0,
        "uniform_target_count_checks": 0,
    }
    for denominator in range(1, 202, 2):
        states = list(range(denominator + 1))
        for depth in range(1, 21):
            states = [2 * min(a, denominator - a) for a in states]
            actual = {}
            for numerator, target in enumerate(states):
                actual.setdefault(target, []).append(numerator)
                counts["forward_grid_points"] += 1
            for target in range(denominator + 1):
                if target % 2:
                    assert target not in actual
                    try:
                        inverse_tent_grid(target, denominator, depth)
                    except ValueError:
                        pass
                    else:
                        raise AssertionError("An odd target was accepted")
                    counts["unattainable_output_cases"] += 1
                    continue
                predicted = inverse_tent_grid(target, denominator, depth)
                assert list(predicted) == actual[target]
                assert len(set(predicted)) == 2
                assert sorted(a % 2 for a in predicted) == [0, 1]
                counts["parity_pair_checks"] += 1
                for numerator in predicted:
                    assert gcd(numerator, denominator) == gcd(target, denominator)
                    counts["inverse_gcd_checks"] += 1
                counts["attainable_output_cases"] += 1

    examples = []
    for p, q in ((5, 7), (7, 11), (11, 13), (13, 17)):
        denominator = p * q
        observed = sum(
            1 for target in range(2, denominator, 2)
            if 1 < gcd(target, denominator) < denominator
        )
        assert observed == (p + q - 2) // 2
        examples.append({
            "N": denominator,
            "p": p,
            "q": q,
            "nonzero_even_targets": (denominator - 1) // 2,
            "factor_bearing_targets": observed,
            "exact_probability_numerator": p + q - 2,
            "exact_probability_denominator": denominator - 1,
        })
        counts["uniform_target_count_checks"] += 1

    result = {
        "author_label": "Dom the Developer",
        "scope": "Finite-grid inverse audit; no unknown factor recovery",
        "reference": "Literal recurrence a <- 2 min(a,N-a)",
        "odd_denominators": "1..201 inclusive",
        "depths": "1..20 inclusive",
        "source_sha256": {
            path.name: hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (Path(__file__), root / "benchmark_inverse_tent.py")
        },
        "counts": counts,
        "all_passed": True,
        "probability_examples": examples,
    }
    (root / "small_inverse_audit.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
