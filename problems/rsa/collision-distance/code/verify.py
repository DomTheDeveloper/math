#!/usr/bin/env python3
"""Exact toy checks for sawtooth collisions, by Dom the Developer.

This is a finite geometry audit, not an RSA factorization benchmark.
The prime pairs are generated first, so their factors are known.
Run with Python 3; only the standard library is required.
"""

from fractions import Fraction
from math import isqrt, log, log10, log2
import json


def small_primes(limit):
    return [n for n in range(2, limit + 1)
            if all(n % d for d in range(2, isqrt(n) + 1))]


def vertices(limit=101):
    primes = small_primes(limit)
    rows = []
    for rank, p in enumerate(primes, start=1):
        for smaller_rank, q in enumerate(primes[:rank - 1], start=1):
            i = (rank - 1) * (rank - 2) // 2 + smaller_rank
            rows.append({'i': i, 'p': p, 'q': q, 'N': p * q})
    return rows


def earlier_crossings(points, target):
    """Strict interior crossings of segments before the target vertex."""
    n = target['N']
    result = []
    for left, right in zip(points, points[1:]):
        if right['i'] > target['i']:
            break
        if min(left['N'], right['N']) < n < max(left['N'], right['N']):
            x = Fraction(left['i']) + Fraction(n - left['N'], right['N'] - left['N'])
            result.append(str(x))
    return result


def audit():
    points = vertices()
    products = [v['N'] for v in points]
    crosses = [earlier_crossings(points, v) for v in points]
    target = next(v for v in points if v['N'] == 65)
    first_post = next(v for v in points if v['N'] >= 65)
    residuals = []
    for p in [7, 11, 13, 17, 19, 23, 31]:
        q = min(small_primes(p - 1), key=lambda q: abs(Fraction(65, p) - q))
        delta = abs(Fraction(65, p) - q)
        residuals.append({'p': p, 'nearest_prime_q': q,
                          'normalized_distance': str(delta),
                          'signed_product_residual': 65 - p * q})
    ln_p = 1024 * log(2)
    log10_i = 2048 * log10(2) - log10(2) - 2 * log10(ln_p)
    return {
        'author': 'Dom the Developer',
        'scope': 'All distinct prime pairs p>q with p<=101; exact rational crossings.',
        'index': 'i=(rank(p)-1)*(rank(p)-2)/2+rank(q), ranks start at 1',
        'vertices': len(points),
        'distinct_product_heights': len(set(products)),
        'targets_with_earlier_false_crossing': sum(bool(xs) for xs in crosses),
        'total_earlier_false_crossings': sum(map(len, crosses)),
        'target_65': {
            'vertex': target,
            'earlier_crossings': earlier_crossings(points, target),
            'first_vertical_post': first_post,
        },
        'normalized_prime_row_distances_for_65': residuals,
        'scale_estimate': {
            'assumption': 'Illustrative p approximately 2^1024; leading prime-counting asymptotic only.',
            'formula': 'i approximately p^2 / (2*(ln p)^2)',
            'log10_i': log10_i,
            'log2_i': log10_i / log10(2),
            'log2_one_billion': log2(10**9),
            'log10_2_to_1024': 1024 * log10(2),
        },
        'limitation': 'The toy audit establishes geometry properties only. It neither recovers unknown large factors nor measures a factoring algorithm.',
    }


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
