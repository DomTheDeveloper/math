#!/usr/bin/env python3
"""Exact checks for reversible geometric encodings.

By Dom the Developer.

The inputs are known factors. This program does not select unknown factors
from N. Large fixtures are deterministic positive integers, not cryptographic
keys and not asserted to be prime. Their product is formed after the factors.
Only Python's standard library is required.
"""

from __future__ import annotations

from fractions import Fraction
from hashlib import shake_256, sha256
from math import isqrt
from pathlib import Path
from statistics import median
from time import perf_counter
import json
import platform
import sys


ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts"
K = 289
C = 17
SEED = "Dom the Developer / prime-pair-geometry / known-input fixtures / v1"


def primes_up_to(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            for multiple in range(p * p, limit + 1, p):
                flags[multiple] = 0
    return [i for i, prime in enumerate(flags) if prime]


def circle_encode(p: int, q: int) -> tuple[Fraction, Fraction, Fraction]:
    n = p * q
    radius = Fraction(n, n + K)
    denominator = p * p + q * q
    x = radius * Fraction(p * p - q * q, denominator)
    y = radius * Fraction(2 * n, denominator)
    return radius, x, y


def check_known_pair(p: int, q: int) -> tuple[Fraction, Fraction, Fraction]:
    """Verify identities against the supplied positive integer pair."""
    assert p > 0 and q > 0
    n = p * q
    radius, x, y = circle_encode(p, q)
    assert 0 < radius < 1 and y > 0
    assert x * x + y * y == radius * radius
    assert K * radius / (1 - radius) == n

    # Check exact squares before taking integer square roots. A floor square
    # root alone would be too weak to certify an exact inverse identity.
    p_squared = n * (radius + x) / y
    q_squared = n * (radius - x) / y
    assert p_squared == p * p and q_squared == q * q
    assert p_squared.denominator == q_squared.denominator == 1
    assert isqrt(p_squared.numerator) == p
    assert isqrt(q_squared.numerator) == q

    a = Fraction(p, p + q + C)
    b = Fraction(q, p + q + C)
    w = Fraction(C, p + q + C)
    assert a > 0 and b > 0 and w > 0
    assert a + b + w == 1
    assert a * b == Fraction(n, C * C) * w * w
    assert C * a / w == p and C * b / w == q

    # The original square-to-disk map has a rational squared radius. It is
    # different from the product-radius map above, so check it separately.
    u = Fraction(p - C, p + C)
    v = Fraction(q - C, q + C)
    old_radius_squared = u * u + v * v - u * u * v * v
    assert 0 <= old_radius_squared < 1
    assert 1 - old_radius_squared == Fraction(
        16 * C * C * n, (n + C * (p + q) + C * C) ** 2
    )
    return radius, x, y


def fixed_integer(bits: int, index: int, label: str) -> int:
    """Deterministic known input; no primality test or cryptographic use."""
    digest = shake_256(f"{SEED}/{bits}/{index}/{label}".encode()).digest((bits + 7) // 8)
    value = int.from_bytes(digest, "big") & ((1 << bits) - 1)
    # Both high bits set guarantee p*q has exactly 2*bits bits.
    return value | (3 << (bits - 2)) | 1


def build_fixtures() -> tuple[dict, float]:
    started = perf_counter()
    counts = {64: 4, 128: 4, 256: 4, 512: 4, 1024: 12, 2048: 4}
    rows = []
    for bits, count in counts.items():
        for index in range(count):
            p = fixed_integer(bits, index, "p")
            q = fixed_integer(bits, index, "q")
            p, q = max(p, q), min(p, q)
            assert p != q
            n = p * q
            assert p.bit_length() == q.bit_length() == bits
            assert n.bit_length() == 2 * bits
            rows.append({
                "id": f"known-{2*bits}-bit-product-{index:02d}",
                "factor_bits": bits,
                "product_bits": 2 * bits,
                "p": str(p),
                "q": str(q),
                "N": str(n),
            })
    generation_seconds = perf_counter() - started
    return {
        "schema_version": 1,
        "author": "Dom the Developer",
        "purpose": "Known-factor arithmetic fixtures; no unknown-factor recovery",
        "security_status": "Not keys; no cryptographic security claim",
        "primality_status": "Large factors are positive integers; primality is not asserted or required",
        "generation": {
            "seed": SEED,
            "method": "SHAKE256-derived integers with both top bits and the low bit set; factors chosen before multiplying",
            "randomness": "Public deterministic fixtures, not cryptographic randomness",
        },
        "fixtures": rows,
    }, generation_seconds


def selector_checks() -> dict:
    # A finite toy counterexample only. This is not a general factor search.
    n = 589
    assert 19 * 31 == n
    assert 24**2 < n < 25**2
    assert primes_up_to(29)[-2:] == [23, 29]
    assert n % 23 == 14

    nonmonotone = [{"d": d, "remainder": 221 % d, "divides": 221 % d == 0}
                  for d in [12, 13, 14]]
    assert [row["divides"] for row in nonmonotone] == [False, True, False]
    assert isqrt(221) ** 2 != 221

    # Exactly perturb the known ratio in a few small examples. Sufficient
    # accuracy is proved in selector_audit.md; here we verify that the exact
    # squared recovered values remain inside each rounding cell.
    precision_examples = []
    for p, q in [(17, 13), (31, 19), (43, 41), (199, 197)]:
        n = p * q
        true_ratio = Fraction(q, p)
        error = Fraction(1, 16 * (isqrt(2 * n) + 1))
        for sign in [-1, 1]:
            estimate = true_ratio + sign * error
            estimate = max(Fraction(1, 2), min(Fraction(1), estimate))
            recovered_p_squared = Fraction(n, 1) / estimate
            recovered_q_squared = n * estimate
            assert Fraction(2*p-1, 2)**2 < recovered_p_squared < Fraction(2*p+1, 2)**2
            assert Fraction(2*q-1, 2)**2 < recovered_q_squared < Fraction(2*q+1, 2)**2
        precision_examples.append({
            "p": p, "q": q, "N": n,
            "known_ratio": str(true_ratio),
            "tested_absolute_perturbation": str(error),
            "both_signed_perturbations_in_correct_rounding_cells": True,
        })
    return {
        "continuous_balance_selector": {
            "N": 221,
            "selected_factors": "sqrt(221), sqrt(221)",
            "integer_pair": False,
            "interpretation": "The top of the new circle decodes to the balanced real pair; valid for prime squares under a semiprime promise, not for nonsquares",
        },
        "nearest_prime_to_sqrt_counterexample": {
            "N": 589, "known_prime_pair": [19, 31],
            "nearest_prime": 23, "remainder": 14,
            "exact_location_of_root": "24 < sqrt(589) < 25; neighboring primes are 23 and 29",
        },
        "divisibility_is_not_monotone": {"N": 221, "observations": nonmonotone},
        "precision_examples": precision_examples,
        "scope": "These reject the named proposed rules only; they do not rule out every possible N-only selector",
    }


def main() -> None:
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    small_primes = primes_up_to(199)
    assert len(small_primes) == 46
    seen_points = set()
    seen_radii = set()
    started = perf_counter()
    for p in small_primes:
        for q in small_primes:
            radius, x, y = check_known_pair(p, q)
            seen_points.add((x, y))
            seen_radii.add(radius)
    small_seconds = perf_counter() - started
    assert len(seen_points) == 2116
    assert len(seen_radii) == 1081

    fixtures, generation_seconds = build_fixtures()
    fixture_bytes = (json.dumps(fixtures, indent=2, sort_keys=True) + "\n").encode()
    (ARTIFACTS / "fixtures.json").write_bytes(fixture_bytes)
    per_size = {}
    individual_results = []
    for item in fixtures["fixtures"]:
        p, q, n = int(item["p"]), int(item["q"]), int(item["N"])
        assert p*q == n
        started = perf_counter()
        check_known_pair(p, q)
        elapsed = perf_counter() - started
        per_size.setdefault(item["product_bits"], []).append(elapsed)
        individual_results.append({
            "id": item["id"], "passed": True,
            "encode_and_identity_and_inverse_seconds": elapsed,
        })
    grouped = [{
        "product_bits": bits, "factor_bits": bits//2, "count": len(times),
        "passed": len(times),
        "total_arithmetic_seconds": sum(times),
        "median_arithmetic_seconds": median(times),
        "maximum_arithmetic_seconds": max(times),
    } for bits, times in sorted(per_size.items())]

    report = {
        "schema_version": 1,
        "author": "Dom the Developer",
        "date": "2026-12-07",
        "purpose": "Exact verification of identities and known-input coordinate inversion",
        "status": {
            "coordinate_identities": "checked on listed examples; general proofs supplied in paper",
            "unknown_factor_recovery": "not performed",
            "general_N_only_selector": "not established",
            "secure_RSA_2048_factoring_claim": False,
        },
        "environment": {"python": sys.version.split()[0], "platform": platform.platform()},
        "scales": {"circle_K": K, "original_circle_s": C, "triangle_c": C},
        "small_prime_pairs": {
            "maximum_prime": 199, "prime_count": 46,
            "ordered_pairs": 2116, "passed": 2116,
            "distinct_exact_circle_points": len(seen_points),
            "distinct_product_radii": len(seen_radii),
            "arithmetic_seconds": small_seconds,
        },
        "large_known_integer_fixtures": {
            "fixture_count": len(fixtures["fixtures"]),
            "fixture_file_sha256": sha256(fixture_bytes).hexdigest(),
            "input_construction_seconds": generation_seconds,
            "primality_status": fixtures["primality_status"],
            "security_status": fixtures["security_status"],
            "by_product_size": grouped,
            "individual_results": individual_results,
            "timing_interpretation": "Single-run wall times for encoding, exact identities and inverse checks on supplied factors; not timings for factoring N",
        },
        "selector_audit": selector_checks(),
        "cost_record": {
            "T_build": "0 for the algebraic map; finite verification fixture construction reported separately",
            "T_setup": "O(n) to represent radius as the unreduced rational pair (N,N+K), K fixed",
            "T_online": "N-only prime-point selection remains unresolved",
            "T_verify": "Polynomial for supplied-coordinate algebra and multiplication checks",
            "S_index": "0 for the algebraic map; no factor lookup index is constructed",
            "S_peak": "O(n)-bit radius representation; total verifier storage includes the stated finite fixtures",
            "first_answer_and_amortization": "No first-answer factoring or amortized factorization timing is reported",
        },
    }
    (ARTIFACTS / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "small_prime_pairs_passed": report["small_prime_pairs"]["passed"],
        "small_prime_pair_seconds": small_seconds,
        "large_fixture_count": len(fixtures["fixtures"]),
        "fixture_generation_seconds": generation_seconds,
        "large_fixture_summary": grouped,
        "selector_counterexamples_checked": True,
        "general_N_only_selector_established": False,
    }, indent=2))


if __name__ == "__main__":
    main()
