#!/usr/bin/env python3
"""Generate 100 disposable, explicitly factored RSA-shaped test fixtures.

By Dom the Developer. No target inputs, deterministic seed, key export, or
factoring attempt is used. The public fixtures include p and q and are unsuitable
for production. This generator takes no arguments and refuses to overwrite data.
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import platform
import sys
import time

import cryptography
from cryptography.hazmat.backends.openssl.backend import backend
from cryptography.hazmat.primitives.asymmetric import rsa


COUNT, BITS, K, E, MAX_ATTEMPTS = 100, 2048, 1024, 65537, 1000
FIXTURE_FILE = Path(__file__).resolve().parent / "disposable-rsa2048-fixtures.json"


def main() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("This fixed-count fixture generator accepts no arguments.")
    if FIXTURE_FILE.exists():
        raise SystemExit("Fixture file already exists; refusing to overwrite public witnesses.")
    threshold = 1 << (2 * K - 1)
    lower = math.isqrt(threshold)
    if lower * lower < threshold:
        lower += 1
    upper, minimum_gap = (1 << K) - 1, 1 << (K - 100)
    fixtures, rejections, seen_moduli = [], [], set()
    rejection_counts: Counter[str] = Counter()
    generation_seconds = filtering_seconds = 0.0
    started_utc = datetime.now(timezone.utc).isoformat()
    wall_start = time.perf_counter()
    for attempt in range(1, MAX_ATTEMPTS + 1):
        generation_start = time.perf_counter()
        numbers = rsa.generate_private_key(public_exponent=E, key_size=BITS).private_numbers()
        generation_seconds += time.perf_counter() - generation_start
        filtering_start = time.perf_counter()
        q, p = sorted((numbers.p, numbers.q))
        N, lam = numbers.public_numbers.n, math.lcm(p - 1, q - 1)
        reasons = []
        predicates = {
            "product_mismatch": N == p * q,
            "modulus_length": N.bit_length() == BITS,
            "factor_lengths": p.bit_length() == K and q.bit_length() == K,
            "factor_numerical_bounds": lower <= q < p <= upper,
            "gap_too_small": p - q > minimum_gap,
            "public_exponent_not_coprime": math.gcd(E, p - 1) == math.gcd(E, q - 1) == 1,
            "public_exponent_mismatch": numbers.public_numbers.e == E,
            "private_exponent_inverse": (E * numbers.d - 1) % lam == 0,
            "private_exponent_too_small": numbers.d > 1 << K,
            "duplicate_modulus": N not in seen_moduli,
        }
        reasons = [name for name, passed in predicates.items() if not passed]
        if reasons:
            rejections.append({"attempt": attempt, "reasons": reasons})
            rejection_counts.update(reasons)
        else:
            seen_moduli.add(N)
            fixtures.append({
                "id": f"disposable-{len(fixtures) + 1:03d}",
                "N": str(N), "p": str(p), "q": str(q), "e": E,
                "annotation": "Public disposable fixture. Its generating prime factors are explicit test witnesses, not factors recovered by an algorithm.",
                "generator_observations": {
                    "private_exponent_inverse_mod_lambda_checked": True,
                    "private_exponent_greater_than_2_to_1024_checked": True,
                    "private_exponent_bit_length": numbers.d.bit_length(),
                },
            })
        filtering_seconds += time.perf_counter() - filtering_start
        if len(fixtures) == COUNT:
            break
    else:
        raise RuntimeError(f"Failed to collect {COUNT} accepted fixtures in {MAX_ATTEMPTS} attempts.")
    report = {
        "author": "Dom the Developer",
        "purpose": "Public known-factor fixtures for structural mathematical auditing only. No factoring performance or cryptographic security claim is made.",
        "count": COUNT, "bits": BITS, "factor_bits": K, "e": E,
        "generator": {
            "library": "cryptography", "library_version": cryptography.__version__,
            "backend": backend.openssl_version_text(), "python_version": platform.python_version(),
            "call": "rsa.generate_private_key(public_exponent=65537, key_size=2048)",
            "randomness": "The standard generator's OpenSSL secure random source; no caller seed or deterministic RNG was supplied.",
            "evidence_limit": "Primality is supported by the standard library's key-generation procedure. No formal primality certificate, FIPS module validation, or full FIPS key-generation compliance assessment is supplied.",
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
        "selection": {
            "attempts": attempt, "accepted": len(fixtures), "rejected": len(rejections),
            "rejection_counts": dict(sorted(rejection_counts.items())), "rejections": rejections,
            "resampling": "Candidates failing a listed numerical or arithmetic condition are rejected before fixture inclusion.",
            "lower_factor_bound_A": str(lower), "upper_factor_bound_P": str(upper),
            "strict_gap_lower_bound": str(minimum_gap),
        },
        "timings": {
            "interpretation": "Generation and fixture filtering only; these are not factoring or solver runtimes.",
            "started_utc": started_utc, "finished_utc": datetime.now(timezone.utc).isoformat(),
            "key_generation_seconds": generation_seconds, "filtering_seconds": filtering_seconds,
            "total_wall_seconds_before_serialization": time.perf_counter() - wall_start,
        },
        "fixtures": fixtures,
    }
    FIXTURE_FILE.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "GENERATED_DISPOSABLE_PUBLIC_FIXTURES",
        "accepted": len(fixtures), "attempts": attempt, "rejected": len(rejections),
        "key_generation_seconds": generation_seconds,
        "fixture_file_sha256": hashlib.sha256(FIXTURE_FILE.read_bytes()).hexdigest(),
    }, indent=2))


if __name__ == "__main__":
    main()
