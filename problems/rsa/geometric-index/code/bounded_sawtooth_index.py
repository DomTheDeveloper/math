#!/usr/bin/env python3
"""Exact reverse indexing for the small prime-pair sawtooth.

Byline: Dom the Developer.
Domain: products of two DISTINCT primes, with global index i(6) = 1.
Rows increase in the larger prime; columns increase in the smaller prime.

This educational implementation is deliberately bounded to 20 input bits.
Its fast queries use an explicitly precomputed table of 2**bits entries.
It is not an efficient algorithm for unrestricted large integers.
Only the Python standard library is required.
"""

from __future__ import annotations

import argparse
from array import array
from dataclasses import dataclass
import hashlib
import json
from math import isqrt
from pathlib import Path
import platform
import random
from statistics import median
import sys
from time import perf_counter_ns


MAX_BITS = 20


def primes_through(limit: int) -> array:
    """Sieve the primes through limit; temporary sieve storage is released."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            first = p * p
            count = (limit - first) // p + 1
            flags[first : limit + 1 : p] = b"\x00" * count
    return array("I", (p for p in range(2, limit + 1) if flags[p]))


def decode_ranks(index: int) -> tuple[int, int]:
    """Return (smaller prime rank s, larger prime rank r), both one-based."""
    if not isinstance(index, int) or isinstance(index, bool) or index < 1:
        raise ValueError("index must be a positive integer")
    r = (3 + isqrt(8 * index - 7)) // 2
    s = index - (r - 1) * (r - 2) // 2
    return s, r


@dataclass
class BoundedSawtooth:
    bits: int
    values: array
    primes: array
    valid_count: int
    max_stored_index: int

    @property
    def limit(self) -> int:
        return (1 << self.bits) - 1

    def index(self, n: int) -> int | None:
        """Exact global index, or None when n has no point in this graph."""
        if not isinstance(n, int) or isinstance(n, bool):
            raise TypeError("N must be an integer")
        if not 0 <= n < len(self.values):
            raise ValueError(f"N must be between 0 and {self.limit}")
        return self.values[n] or None

    def describe(self, n: int) -> dict:
        index = self.index(n)
        if index is None:
            return {"N": n, "index": None, "reason": "not two distinct primes"}
        s, r = decode_ranks(index)
        return {
            "N": n,
            "index": index,
            "smaller_prime": self.primes[s - 1],
            "larger_prime": self.primes[r - 1],
            "smaller_rank": s,
            "larger_rank": r,
        }


def build_index(bits: int = MAX_BITS) -> BoundedSawtooth:
    """Build all answers for 0 <= N < 2**bits, including invalid-input markers."""
    if not isinstance(bits, int) or isinstance(bits, bool) or not 3 <= bits <= MAX_BITS:
        raise ValueError(f"bits must be between 3 and {MAX_BITS}")
    limit = (1 << bits) - 1
    primes = primes_through(limit // 2)
    values = array("I", [0]) * (limit + 1)
    if values.itemsize != 4:
        raise RuntimeError("this demonstration requires a 32-bit unsigned I array")
    rank_count = len(primes)
    full_row_bound = rank_count * (rank_count - 1) // 2
    if full_row_bound >= (1 << 32):
        raise OverflowError("32-bit indices are insufficient")

    valid_count = 0
    max_index = 0
    for r, q in enumerate(primes, start=1):
        if r == 1:
            continue
        base = (r - 1) * (r - 2) // 2
        # r and s remain GLOBAL prime ranks. Omitted large products do not
        # compress or renumber the indices of the original infinite graph.
        for zero_based_s in range(r - 1):
            p = primes[zero_based_s]
            product = p * q
            if product > limit:
                break
            index = base + zero_based_s + 1
            values[product] = index
            valid_count += 1
            if index > max_index:
                max_index = index
    return BoundedSawtooth(bits, values, primes, valid_count, max_index)


def validate_exhaustively(table: BoundedSawtooth) -> dict:
    """Independent SPF classification of EVERY input, plus index round trips.

    The builder enumerates prime pairs. This verifier independently sieves
    smallest prime factors, classifies each integer, and reconstructs ranks.
    Validation time and temporary storage are not query-time claims.
    """
    started = perf_counter_ns()
    limit = table.limit
    spf = array("I", [0]) * (limit + 1)
    root = isqrt(limit)
    for p in range(2, limit + 1):
        if spf[p] == 0:
            spf[p] = p
            if p <= root:
                for n in range(p * p, limit + 1, p):
                    if spf[n] == 0:
                        spf[n] = p
    independently_ranked_primes = {
        p: rank
        for rank, p in enumerate(
            (p for p in range(2, limit // 2 + 1) if spf[p] == p), start=1
        )
    }
    if list(independently_ranked_primes) != list(table.primes):
        raise AssertionError("prime enumeration mismatch")
    valid = 0
    for n in range(limit + 1):
        expected = 0
        p = spf[n]
        q = n // p if p else 0
        if p >= 2 and p < q and spf[q] == q:
            s = independently_ranked_primes[p]
            r = independently_ranked_primes[q]
            expected = (r - 1) * (r - 2) // 2 + s
            valid += 1
        actual = table.values[n]
        if actual != expected:
            raise AssertionError(f"wrong index for N={n}: {actual} != {expected}")
        if actual:
            s, r = decode_ranks(actual)
            if not (1 <= s < r <= len(table.primes)):
                raise AssertionError(f"invalid ranks at N={n}")
            if table.primes[s - 1] * table.primes[r - 1] != n:
                raise AssertionError(f"round-trip mismatch at N={n}")
    if valid != table.valid_count:
        raise AssertionError("valid entry count mismatch")
    # Public API behavior for integers without a point and out-of-range values.
    for n in (0, 1, 4):
        if n <= limit and table.index(n) is not None:
            raise AssertionError(f"invalid N={n} accepted")
    for n in (-1, limit + 1):
        try:
            table.index(n)
        except ValueError:
            pass
        else:
            raise AssertionError("out-of-range query accepted")
    return {
        "all_inputs_checked": limit + 1,
        "valid_products_checked": valid,
        "incorrect_entries": 0,
        "validation_seconds": (perf_counter_ns() - started) / 1e9,
    }


def query_batch(table: BoundedSawtooth, inputs: list[int]) -> int:
    checksum = 0
    lookup = table.index
    for n in inputs:
        checksum += lookup(n) or 0
    return checksum


def run_benchmark() -> dict:
    records = []
    for bits in (12, 16, 20):
        build_seconds = []
        table = None
        for _ in range(3):
            table = None  # Release the previous table outside the timed region.
            started = perf_counter_ns()
            table = build_index(bits)
            build_seconds.append((perf_counter_ns() - started) / 1e9)
        assert table is not None
        validation = validate_exhaustively(table)
        rng = random.Random(20261209 + bits)
        inputs = [rng.randrange(table.limit + 1) for _ in range(100_000)]
        # Input generation and this full warm-up are outside the timed batches.
        checksum = query_batch(table, inputs)
        query_seconds = []
        for _ in range(5):
            started = perf_counter_ns()
            observed = query_batch(table, inputs)
            elapsed = (perf_counter_ns() - started) / 1e9
            if observed != checksum:
                raise AssertionError("query checksum changed")
            query_seconds.append(elapsed)
        records.append({
            "bits": bits,
            "maximum_N": table.limit,
            "table_entries": len(table.values),
            "valid_products": table.valid_count,
            "prime_count_through_half_limit": len(table.primes),
            "maximum_stored_index": table.max_stored_index,
            "table_payload_bytes": len(table.values) * table.values.itemsize,
            "prime_payload_bytes": len(table.primes) * table.primes.itemsize,
            "build_seconds": build_seconds,
            "median_build_seconds": median(build_seconds),
            "query_batch_size": len(inputs),
            "query_seconds": query_seconds,
            "median_query_microseconds": median(query_seconds) * 1e6 / len(inputs),
            "query_checksum": checksum,
            "validation": validation,
            "examples": [table.describe(n) for n in (6, 35, 77, 118, 119, 121, 127, 218, 219, 221, 30)],
        })
    return {
        "byline": "Dom the Developer",
        "definition": "i(p*q)=(r-1)*(r-2)//2+s, p=P_s<q=P_r; i(6)=1",
        "scope": "Exact bounded lookup, at most 20 input bits; no unrestricted large-N claim",
        "python": sys.version,
        "platform": platform.platform(),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "methodology": {
            "build": "Three complete builds per range; median reported",
            "queries": "Five batches of 100000 fixed-seed uniformly sampled N, including nonmatches",
            "timed_query_work": "Python loop, checked public index method, sentinel interpretation, checksum",
            "excluded_query_work": "Table construction, validation, input generation, full warm-up, file I/O",
            "memory": "Exact retained array payloads; excludes Python object overhead and temporary validation arrays",
        },
        "ranges": records,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=20, choices=range(3, MAX_BITS + 1))
    parser.add_argument("--query", type=int, nargs="+", default=[119, 118, 218, 219, 221, 121, 30])
    parser.add_argument("--benchmark", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.benchmark:
        result = run_benchmark()
    else:
        table = build_index(args.bits)
        result = {
            "bits": table.bits,
            "maximum_N": table.limit,
            "results": [table.describe(n) for n in args.query],
        }
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
