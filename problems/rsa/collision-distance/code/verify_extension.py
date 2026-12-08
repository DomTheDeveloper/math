#!/usr/bin/env python3
"""Exact finite checks for collision geometry, by Dom the Developer.

Products are constructed from known primes at most 101. This is not a
cryptographic factor-recovery benchmark. Trigonometric conditions are checked
using exact divisibility, with no floating-point minimizer.
"""

from fractions import Fraction
from math import isqrt
import json


def primes_through(bound):
    return [n for n in range(2, bound + 1)
            if all(n % d for d in range(2, isqrt(n) + 1))]


def false_centers(n, start, end):
    result = []
    exclusions = []
    for m in range(start, end + 1):
        divisor = n % m == 0
        center_equals_one = (2 * n) % m == 0 and ((2 * n) // m) % 2 == 1
        if divisor:
            exclusions.append({'center': m, 'reason': 'divisor zero'})
        elif center_equals_one:
            exclusions.append({'center': m, 'reason': 'center energy equals one'})
        else:
            result.append(m)
    return result, exclusions


def audit_wave(p, q):
    n = p * q
    mmax = (isqrt(4 * n) - 1) // 2
    direct, direct_exclusions = false_centers(n, 3, mmax)
    direct_bound = mmax - 3 - int(2 * q <= mmax)
    assert q <= mmax
    assert len(direct) == direct_bound
    lower = (isqrt(4 * n) + 3) // 2
    upper = (n - 1) // 2
    reciprocal, reciprocal_exclusions = false_centers(n, lower, upper)
    reciprocal_bound = upper - lower - int(lower <= 2 * q <= upper) - int(lower <= 2 * p <= upper)
    assert lower <= p <= upper
    assert len(reciprocal) == reciprocal_bound
    assert reciprocal_bound >= upper - lower - 2
    # The last reciprocal cell always excludes the true zero and has E(center)<1.
    assert upper in reciprocal
    return {
        'N': n, 'p': p, 'q': q, 'bit_length': n.bit_length(),
        'M': mmax, 'direct_cell_bound': direct_bound,
        'direct_excluded_centers': direct_exclusions,
        'L': lower, 'U': upper, 'reciprocal_cell_bound': reciprocal_bound,
        'reciprocal_excluded_centers': reciprocal_exclusions,
        'explicit_false_well': {
            'left_endpoint': '2',
            'right_endpoint': str(Fraction(2 * n, n - 2)),
            'interior_test_point': str(Fraction(2 * n, n - 1)),
            'upper_energy_bound': '4*pi^2/(N-1)^2',
        },
    }


def audit():
    primes = primes_through(101)
    cases = [audit_wave(p, q) for p in primes if p > 2
             for q in primes if 2 < q < p]
    records = []
    vertex_count = 0
    record_max = -1
    row_reports = []
    for rank, p in enumerate(primes, start=1):
        if rank == 1:
            continue
        row_count = 0
        for smaller_rank, q in enumerate(primes[:rank - 1], start=1):
            i = (rank - 1) * (rank - 2) // 2 + smaller_rank
            n = p * q
            vertex_count += 1
            if n > record_max:
                records.append(i)
                row_count += 1
            record_max = max(record_max, n)
        if rank == 2:
            predicted, threshold = 1, None
        else:
            a, b = primes[rank - 2], primes[rank - 3]
            threshold = Fraction(a * b, p)
            predicted = (rank - 1) - sum(q <= threshold for q in primes)
        assert row_count == predicted
        row_reports.append({'p': p, 'rank': rank,
                            'threshold_q': str(threshold) if threshold else None,
                            'record_vertices': predicted})
    selected_n = [15, 21, 35, 51, 65, 77, 143, 221, 323, 899, 9797]
    selected = [next(c for c in cases if c['N'] == n) for n in selected_n]
    return {
        'author': 'Dom the Developer',
        'method': 'Exact integer and rational verification on known toy prime pairs.',
        'scope': {'maximum_prime': 101, 'maximum_product': max(c['N'] for c in cases),
                  'maximum_product_bit_length': max(c['bit_length'] for c in cases)},
        'wave_theorems': {
            'odd_distinct_prime_pairs_checked': len(cases),
            'direct_formula_agreements': len(cases),
            'reciprocal_formula_agreements': len(cases),
            'sum_of_reciprocal_lower_bounds': sum(c['reciprocal_cell_bound'] for c in cases),
            'interpretation': 'Lower bounds on distinct positive local minima, not exact total counts. The two bounds must not be added.',
            'selected_examples': selected,
        },
        'record_theorem': {
            'vertices_checked': vertex_count, 'record_heights': len(records),
            'rows_checked': len(row_reports), 'row_formula_agreements': len(row_reports),
            'row_results': row_reports,
        },
        'limitations': [
            'Known-factor toy geometry; no unknown large factors are recovered.',
            'The wave results are not lower bounds for arbitrary factoring algorithms.',
            'No timing or large-number recovery claims are made.',
        ],
    }


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
