"""Fixed small-input validation of the finite Ramanujan identity.

All arithmetic is exact. This file validates an identity; it is not a
factor-recovery program and accepts no command-line target.
"""

from fractions import Fraction
from math import gcd
from pathlib import Path
import json

MAX_N = 256
MAX_B = 64
assert MAX_N <= 4096 and MAX_B <= 64


def main():
    mu = [0] * (MAX_B + 1)
    mu[1] = 1
    for k in range(2, MAX_B + 1):
        mu[k] = -sum(mu[d] for d in range(1, k) if k % d == 0)

    harmonic = [Fraction(0)]
    for j in range(1, MAX_B + 1):
        harmonic.append(harmonic[-1] + Fraction(1, j))

    checked = 0
    zero_cases = 0
    positive_cases = 0
    max_count = 0
    for target in range(1, MAX_N + 1):
        ramanujan = [0] * (MAX_B + 1)
        for d in range(1, MAX_B + 1):
            g = gcd(target, d)
            ramanujan[d] = sum(
                e * mu[d // e] for e in range(1, g + 1) if g % e == 0
            )
        for bound in range(2, MAX_B + 1):
            transformed = harmonic[bound] - 1 + sum(
                (harmonic[bound // d] / d) * ramanujan[d]
                for d in range(2, bound + 1)
            )
            expected = sum(target % k == 0 for k in range(2, bound + 1))
            assert transformed == expected, (target, bound, transformed, expected)
            checked += 1
            zero_cases += expected == 0
            positive_cases += expected > 0
            max_count = max(max_count, expected)

    result = {
        "identity": "D_N(B)=(H_B-1)+sum_{d=2}^B H_floor(B/d)c_d(N)/d",
        "arithmetic": "exact Python integers and fractions.Fraction",
        "target_range": [1, MAX_N],
        "bound_range": [2, MAX_B],
        "pairs_checked": checked,
        "zero_count_cases": zero_cases,
        "positive_count_cases": positive_cases,
        "largest_observed_count": max_count,
        "failures": 0,
        "scope": "fixed bounded identity validation; not an asymptotic benchmark",
    }
    destination = Path(__file__).with_name("spectral-identity-checks.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
