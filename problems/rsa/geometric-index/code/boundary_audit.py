#!/usr/bin/env python3
"""Fixed small-input verification of the geometric boundary identities.

Dom the Developer. This is a mathematical audit with a fixed 20-bit ceiling.
No external modulus input or cryptographic-key processing is implemented.
"""

from bisect import bisect_right
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import hashlib
import json
from math import comb, isqrt, log
from pathlib import Path

from bounded_sawtooth_index import build_index, validate_exhaustively

ROOT = Path(__file__).resolve().parents[1]
MAX_N = (1 << 20) - 1
CHECK_LIMIT = (1 << 16) - 1


def choose(n, k):
    return comb(n, k) if n >= k else 0


def columns(x, primes):
    if not 0 <= x <= MAX_N:
        raise ValueError("fixed audit range exceeded")
    answer = []
    for s, p in enumerate(primes, 1):
        if p * p > x:
            break
        r = bisect_right(primes, x // p)
        weight = choose(r, 3) - choose(s, 3) + s * (r - s)
        answer.append((s, p, r, weight))
    return answer


def weighted_count(x, primes):
    return sum(row[3] for row in columns(x, primes))


def cancelled_index(n, primes, prime_set):
    """Cancel first, then classify the first divisor column; bounded toy use."""
    if not 1 <= n <= MAX_N:
        raise ValueError("fixed audit range exceeded")
    tests = 0
    for s, p in enumerate(primes, 1):
        if p * p >= n:
            break
        tests += 1
        q, remainder = divmod(n, p)
        if remainder:
            continue
        if q not in prime_set:
            return 0, tests, 1, 0
        r = bisect_right(primes, q)
        return choose(r - 1, 2) + s, tests, 1, 1
    return 0, tests, 0, 0


def triangular(t):
    return t * (t + 1) // 2


def squares(t):
    return t * (t + 1) * (2 * t + 1) // 6


def repeated_rank_block(left, right, rank):
    """Sum complete consecutive columns with a supplied common prime count."""
    length = right - left + 1
    return (length * choose(rank, 3)
            - (choose(right + 1, 4) - choose(left, 4))
            + rank * (triangular(right) - triangular(left - 1))
            - (squares(right) - squares(left - 1)))


def grouped_count(x, primes):
    data = columns(x, primes)
    result = 0
    blocks = []
    pos = 0
    while pos < len(data):
        end = pos + 1
        while end < len(data) and data[end][2] == data[pos][2]:
            end += 1
        left, right, rank = data[pos][0], data[end - 1][0], data[pos][2]
        contribution = repeated_rank_block(left, right, rank)
        assert contribution == sum(row[3] for row in data[pos:end])
        result += contribution
        blocks.append({"first_s": left, "last_s": right, "R": rank,
                       "weight": contribution})
        pos = end
    return result, blocks


def prime_zeta_three_interval(primes):
    """Directed-decimal enclosure; omitted prime tail is below integral B..inf."""
    bound = MAX_N // 2
    with localcontext() as ctx:
        ctx.prec = 50
        ctx.rounding = ROUND_FLOOR
        lower = sum((Decimal(1) / Decimal(int(p) ** 3) for p in primes), Decimal(0))
    with localcontext() as ctx:
        ctx.prec = 50
        ctx.rounding = ROUND_CEILING
        upper_partial = sum((Decimal(1) / Decimal(int(p) ** 3) for p in primes), Decimal(0))
        tail = Decimal(1) / Decimal(2 * bound * bound)
        upper = upper_partial + tail
    return {"lower": str(lower), "upper": str(upper),
            "prime_cutoff": bound, "tail_upper_bound": str(tail),
            "method": "50-digit directed Decimal arithmetic; prime tail <= sum_{n>B}n^-3 < 1/(2B^2)"}


def run():
    table = build_index(20)
    small = build_index(16)
    independent = validate_exhaustively(small)
    primes = table.primes
    prime_set = set(primes)
    prefix = 0
    previous = 0
    cancellation_tests = 0
    prime_count_calls = 0
    for n in range(CHECK_LIMIT + 1):
        value = weighted_count(n, primes)
        prefix += small.values[n]
        assert value == prefix
        assert value - previous == small.values[n]
        previous = value
        grouped, _ = grouped_count(n, primes)
        assert grouped == value
        if n:
            index, tests, _, rank_calls = cancelled_index(n, primes, prime_set)
            assert index == small.values[n], (n, index, small.values[n])
            cancellation_tests += tests
            prime_count_calls += rank_calls

    supplied_blocks = 0
    for rank in range(1, 31):
        for left in range(1, rank + 1):
            for right in range(left, rank + 1):
                explicit = sum(choose(rank, 3) - choose(s, 3) + s * (rank - s)
                               for s in range(left, right + 1))
                assert repeated_rank_block(left, right, rank) == explicit
                supplied_blocks += 1

    grouping = []
    for bits in (8, 12, 16, 20):
        n = (1 << bits) - 1
        data = columns(n, primes)
        quotients = [n // row[1] for row in data]
        assert all(a > b for a, b in zip(quotients, quotients[1:]))
        grouped, blocks = grouped_count(n, primes)
        assert grouped == sum(row[3] for row in data)
        grouping.append({"bits": bits, "N": n, "prime_columns": len(data),
                         "distinct_floor_quotients": len(set(quotients)),
                         "equal_prime_count_blocks": len(blocks), "W": grouped})

    rank_requests = []
    for n in (119, 221, 2021, 64507, 65498, 65521, 65535):
        current, prior = columns(n, primes), columns(n - 1, primes)
        index, tests, primality_calls, rank_calls = cancelled_index(n, primes, prime_set)
        rank_requests.append({"N": n, "index": index,
                              "paired_sum_prime_count_calls": len(current) + len(prior),
                              "cancelled_prime_candidate_tests": tests,
                              "cancelled_cofactor_primality_tests": primality_calls,
                              "cancelled_final_prime_count_calls": rank_calls})

    p3 = prime_zeta_three_interval(primes)
    approximate_constant = (float(p3["lower"]) + float(p3["upper"])) / 12
    envelope = lambda x: approximate_constant * x ** 3 / log(x) ** 3
    failures = []
    for rank in (4, 14, 54, 100, 160):
        p, q = primes[rank - 1], primes[rank]
        n = p * q
        assert n <= MAX_N
        exact = table.values[n]
        assert exact == rank * (rank + 1) // 2
        delta = envelope(n) - envelope(n - 1)
        failures.append({"smaller_rank": rank, "p": p, "q": q, "N": n,
                         "exact_index": exact, "smooth_envelope_difference_approx": delta,
                         "approximate_ratio_to_exact": delta / exact})

    hashes = {}
    for relative in ("code/bounded_sawtooth_index.py", "code/geometric_identity_demo.py", "code/boundary_audit.py"):
        hashes[relative] = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
    frozen = json.loads((ROOT / "experiments/benchmark_results.json").read_text())
    assert hashes["code/bounded_sawtooth_index.py"] == frozen["source_sha256"]
    record = {
        "author": "Dom the Developer",
        "scope": "Fixed bounded mathematical audit; no external target input and no large-factor recovery claim",
        "weighted_count_cutoffs_checked": CHECK_LIMIT + 1,
        "positive_boundary_differences_checked": CHECK_LIMIT,
        "cancelled_indices_checked": CHECK_LIMIT,
        "grouped_counts_checked": CHECK_LIMIT + 1,
        "supplied_equal_rank_blocks_checked": supplied_blocks,
        "mismatches": 0,
        "independent_16_bit_classification": independent,
        "operation_accounting": {
            "cancelled_candidate_tests_total": cancellation_tests,
            "cancelled_final_prime_count_calls_total": prime_count_calls,
            "warning": "The toy audit uses precomputed prime tables. Counts describe logical operations, not unbounded prime-count complexity or timing speedups."
        },
        "grouping": grouping,
        "fixed_query_operation_counts": rank_requests,
        "prime_zeta_three": p3,
        "smooth_envelope_failures": failures,
        "envelope_numerical_scope": "Displayed finite envelope differences are ordinary floating-point illustrations; the asymptotic failure theorem has a separate mathematical proof.",
        "source_sha256": hashes,
        "formal_verification": "Paper proofs and finite checks. No new Lean kernel verification; no local Lean/Lake compiler was available."
    }
    destination = ROOT / "experiments/boundary_audit.json"
    destination.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({key: record[key] for key in ("weighted_count_cutoffs_checked", "positive_boundary_differences_checked", "cancelled_indices_checked", "supplied_equal_rank_blocks_checked", "mismatches")}))
    print(json.dumps({"grouping": grouping, "fixed_query_operation_counts": rank_requests,
                      "smooth_envelope_failures": failures}))


if __name__ == "__main__":
    run()
