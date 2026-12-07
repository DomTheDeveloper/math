#!/usr/bin/env python3
"""Reproduce exact examples; add --full for the full 4,194,305-term 2048-bit run.

By Dom the Developer. These are constructed arithmetic fixtures, not deployed
keys. Known generating factors are used only to check the results; solve()
receives N and its resource settings, never p or q.
"""

import argparse
import json
import platform
from datetime import datetime, timezone
from math import isqrt
from pathlib import Path

from factor_recovery import DEFAULT_MAX_TERMS, json_safe, solve


def certified_proth(k: int, t: int = 1004, witness: int = 3) -> int:
    """Proth's criterion gives a deterministic primality certificate here."""
    n = (k << t) + 1
    if not (k > 0 and k % 2 == 1 and k < (1 << t)):
        raise ValueError("invalid Proth parameters")
    if pow(witness, (n - 1) // 2, n) != n - 1:
        raise ArithmeticError("Proth witness did not verify")
    return n


def run(full: bool = False) -> dict:
    q = certified_proth(787423)
    p = certified_proth(789223)
    N = p * q
    assert q.bit_length() == p.bit_length() == 1024
    assert N.bit_length() == 2048
    B = isqrt(N)
    assert q <= B < 2 * q and B - q > 2048**2
    near_q = (3 << 1022) + 1
    near_N = near_q * (near_q + 2)
    assert near_N.bit_length() == 2048 and isqrt(near_N) == near_q
    entries = [
        ("small_success", 437, {}, "FACTORED"),
        ("documented_window_miss", 657263, {"exact_limit": 0}, "UNRESOLVED"),
        ("small_exact_selector_recovery", 657263, {}, "FACTORED"),
        ("2048_integer_split_not_prime_certified", near_N, {"width": 0}, "FACTORED"),
        ("2048_prime_square", q * q, {}, "FACTORED"),
        (
            "2048_certified_semiprime_full_window" if full else "2048_certified_semiprime_short_budget",
            N, {"max_terms": DEFAULT_MAX_TERMS if full else 10_000}, "UNRESOLVED",
        ),
    ]
    cases = []
    for label, value, options, expected in entries:
        result = solve(value, **options)
        assert result["status"] == expected, label
        if result["verified"]:
            assert 1 < result["q"] <= result["p"] and result["p"] * result["q"] == value
        if label.startswith("2048_certified_semiprime"):
            assert result["window"]["product_gcd"] == 1
            assert result["window"]["complete"] is full
            assert not result["dyadic"]["first_selector_evaluated"]
        cases.append({"label": label, "options": options, "result": result})
    return {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(), "platform": platform.platform(),
        "full_window": full,
        "fixture": {
            "q_formula": "(787423 << 1004) + 1", "p_formula": "(789223 << 1004) + 1",
            "primality_certificate": "Both satisfy Proth's criterion with witness 3.",
            "B_minus_q": B - q, "small_factor": q, "large_factor": p,
            "inputs_are_synthetic": True,
        },
        "cases": cases,
        "scope": "Exact correctness and one full-width timing; not a random-input success-rate study.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = run(args.full)
    encoded = json.dumps(json_safe(report), indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
        for case in report["cases"]:
            result = case["result"]
            print(f"{case['label']}: {result['status']} ({result['costs']['T_total_seconds']:.6f}s)", flush=True)
    else:
        print(encoded, end="")
