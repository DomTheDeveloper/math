"""Finite arithmetic checks for generalized folds and affine identities.

Public byline: Dom the Developer.
All grids and examples are explicitly classroom-sized. This is not a
factor-recovery service and accepts no arbitrary target argument.
"""

from __future__ import annotations

import hashlib
import json
from math import gcd
from pathlib import Path


def main() -> None:
    counts = {
        "odd_multiplier_output_cases": 0,
        "even_multiplier_output_cases": 0,
        "forward_gcd_checks": 0,
        "affine_signed_checks": 0,
        "even_normalization_checks": 0,
    }
    for n in range(3, 102, 2):
        for multiplier in range(2, 13):
            if gcd(multiplier, n) != 1:
                continue
            states = list(range(n + 1))
            for depth in range(1, 9):
                residues = [(multiplier * a) % (2 * n) for a in states]
                states = [min(r, 2 * n - r) for r in residues]
                actual = {}
                for a, output in enumerate(states):
                    actual.setdefault(output, []).append(a)
                    assert gcd(output, n) == gcd(a, n)
                    counts["forward_gcd_checks"] += 1
                if multiplier % 2:
                    assert set(actual) == set(range(n + 1))
                    inverse_multiplier = pow(multiplier, -depth, 2 * n)
                    for target in range(n + 1):
                        residue = inverse_multiplier * target % (2 * n)
                        predicted = min(residue, 2 * n - residue)
                        assert actual[target] == [predicted]
                        counts["odd_multiplier_output_cases"] += 1
                else:
                    assert set(actual) == set(range(0, n, 2))
                    inverse_multiplier = pow(multiplier, -depth, n)
                    for target in range(0, n, 2):
                        residue = inverse_multiplier * target % n
                        predicted = sorted((residue, n - residue))
                        assert actual[target] == predicted
                        counts["even_multiplier_output_cases"] += 1

    for n in range(3, 202, 2):
        for depth in range(1, 25):
            target = 2
            u = pow((n + 1) // 2, depth, n) * target % n
            power = pow(2, depth, n)
            for shift in range(-5, 6):
                for sign in (-1, 1):
                    left = gcd(sign * u + shift, n)
                    right = gcd(sign * target + shift * power, n)
                    assert left == right
                    counts["affine_signed_checks"] += 1
                    residue = (sign * u + shift) % n
                    normalized = residue if residue % 2 == 0 else n - residue
                    assert 0 <= normalized < n and normalized % 2 == 0
                    assert gcd(normalized, n) == left
                    counts["even_normalization_checks"] += 1

    assert pow(3, 11, 23) == 1 and pow(3, 1, 23) != 1
    assert pow(3, 88, 89) == 1
    assert pow(3, 44, 89) != 1 and pow(3, 8, 89) != 1
    record = {
        "author_label": "Dom the Developer",
        "scope": "Finite-grid arithmetic identities and fixed small certificates",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "multiplier_grid": {
            "odd_denominators": "3..101 inclusive",
            "multipliers": "2..12 inclusive, coprime to the denominator",
            "depths": "1..8 inclusive",
            "reference": "Literal iteration of the one-fold integer map",
        },
        "affine_grid": {
            "odd_denominators": "3..201 inclusive",
            "target": 2,
            "depths": "1..24 inclusive",
            "shifts": "-5..5 inclusive",
            "signs": [-1, 1],
        },
        "counts": counts,
        "base3_order_certificate": {
            "N": 2047,
            "known_primes": [23, 89],
            "orders": [11, 88],
            "first_signed_exponents": [11, 44],
            "first_separating_gap": 11,
        },
        "all_checks_passed": True,
    }
    output = Path(__file__).resolve().parent / "multiplier_extension_results.json"
    output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
