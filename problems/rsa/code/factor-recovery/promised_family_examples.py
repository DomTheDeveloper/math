"""Generated examples for the proved short-window family, not general factoring.

Requires python-flint (0.9.0 was used). Prime generation and primality proving
are recorded separately from the N-only product evaluation. No external input
or target-key interface is provided.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import time

import flint
from flint import fmpz

from verify_framework import terminal_window


def next_proved_prime(start: int) -> int:
    candidate = max(3, start | 1)
    while not fmpz(candidate).is_prime():
        candidate += 2
    return candidate


def run() -> dict:
    rows = []
    for bits in [16, 32, 64, 128, 256]:
        generation_start = time.perf_counter()
        q = next_proved_prime(3 * (1 << (bits // 2 - 2)) + 1)
        p = next_proved_prime(q + 2)
        N = p * q
        generation_seconds = time.perf_counter() - generation_start
        if N.bit_length() != bits or p - q > 2 * bits**2:
            raise RuntimeError("Generated input did not satisfy the declared promise")
        start = time.perf_counter()
        result = terminal_window(N)
        elapsed = time.perf_counter() - start
        if result["gcd"] != q or N // result["gcd"] != p:
            raise RuntimeError("Promised-family theorem check failed")
        a = math.isqrt(N) + 1
        difference = a * a - N
        d = math.isqrt(difference)
        first_fermat_check = d * d == difference and (a - d, a + d) == (q, p)
        rows.append({**result, "q": q, "p": p, "factor_gap": p - q,
                     "gap_bound": 2 * bits**2,
                     "generation_and_proof_seconds": generation_seconds,
                     "N_only_evaluation_seconds": elapsed,
                     "first_fermat_square_check_also_recovers": first_fermat_check,
                     "verified": True})
    return {"scope": "One generated close-factor example per size; not a general-input speed claim",
            "method": "w=b**2; product from max(2,floor(sqrt(N))-w) to floor(sqrt(N)); gcd",
            "promise": "p-q <= 2*b**2",
            "rows": rows,
            "python_flint": flint.__version__,
            "flint": flint.__FLINT_VERSION__,
            "note": "Input generation uses and proves the factors; evaluation receives N only. "
                    "Single-run times are descriptive and are not an asymptotic proof or benchmark comparison."}


if __name__ == "__main__":
    data = run()
    path = Path(__file__).resolve().parent / "promised-family-results.json"
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(path), "rows": [
        {key: row[key] for key in ["bits", "factor_gap", "terms",
                                  "N_only_evaluation_seconds", "verified"]}
        for row in data["rows"]]}, indent=2))
