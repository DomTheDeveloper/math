"""Exact rational reference for two-sided prime-pair approaches.

Run python verify.py with assertions enabled to reproduce results.json and
trace.csv next to this file. The only input promise for point() is N=pq
with two distinct primes. Neither factors nor reference addresses enter it.
No third-party packages are required.
"""
from bisect import bisect_right
from collections import Counter
import csv
from fractions import Fraction as F
from functools import lru_cache
import json
from math import isqrt
from pathlib import Path
from typing import NamedTuple


def primes_through(c):
    """Only the entries 0 through c are allocated."""
    flags = bytearray(b'\x01') * (c + 1)
    flags[:2] = b'\x00\x00'
    for d in range(2, isqrt(c) + 1):
        if flags[d]:
            flags[d*d::d] = bytes((c - d*d)//d + 1)
    return tuple(i for i, prime in enumerate(flags) if prime)


@lru_cache(maxsize=192)
def square_sieve(m):
    """Reuse common square caps in the census, never a table above the cap."""
    return primes_through(m*m)


def coordinates(r, s):
    offset = (r-1)*(r-2)//2
    peak = r*(r-1)//2
    return offset+1, offset+s, peak, peak+1


def stage(n, m):
    """Nested integer lower and upper corners in L,V,T,R order."""
    if n < 6 or m < 1:
        raise ValueError('Require a distinct-prime product and a positive stage')
    c = min(m*m, n//2)
    root = isqrt(n)
    for d in range(2, min(c, root) + 1):
        if n % d == 0:
            a = b = d
            break
    else:
        a, b = c + 1, root
    table = square_sieve(m) if c == m*m else primes_through(c)

    def low(x):
        return bisect_right(table, min(x, c))

    def high(x):
        return low(x) + max(0, x-c)

    r_min = max(2, 1 + low((n-1)//b))
    r_max = high(n//a)
    s_min, s_max = 1 + low(a-1), high(b)
    return coordinates(r_min, s_min), coordinates(r_max, s_max)


def octave(x):
    """floor(log2(1/x)) for positive rational x. No floating point."""
    k = x.denominator.bit_length() - x.numerator.bit_length()
    return k - int(x * F(2)**k > 1)


def cubic_gap(w):
    """Cubic-scale recoil, extended to all integer pass indices."""
    k = octave(w)
    u = 2*(1 - w * F(2)**k)
    start = F(2, 5) * F(8)**(-k)

    def q(t):
        return t**3 * (10 - 15*t + 6*t*t)

    if u <= F(4, 5):
        return start * (1 - F(31, 32)*q(5*u/4))
    return start * (1 + 3*q(5*u - 4)) / 32


def blend_weight(v):
    """140 times the integral of z^3(1-z)^3 from 0 to clamp(v)."""
    z = min(F(1), max(F(0), v))
    return z**4 * (35 - 84*z + 70*z*z - 20*z**3)


class Frame(NamedTuple):
    s: F
    m: int
    weight: F
    below: F
    above: F
    left: tuple
    right: tuple


def point(n, w, mode='direct', vertical=False):
    """Return 4 arms per guide. Choose either x side and either y side.

    w is a positive integer or exact Fraction, with the same vertical distance
    used on both sides of y=n. If vertical=True the arms also tend to the
    guide at infinite height. Otherwise both coordinates diverge at infinity.
    """
    w = F(w)
    if w <= 0 or mode not in ('direct', 'cubic'):
        raise ValueError('Expected w > 0 and mode direct or cubic')
    t = w/(1 + w*w) if vertical else w
    s = t if mode == 'direct' else cubic_gap(t)
    m = max(1, octave(s))
    weight = blend_weight(2 - (1 << (m+1))*s)
    low0, high0 = stage(n, m)
    low1, high1 = stage(n, m+1)
    left = tuple(x + (y-x)*weight - s for x, y in zip(low0, low1))
    right = tuple(x + (y-x)*weight + s for x, y in zip(high0, high1))
    return Frame(s, m, weight, n-w, n+w, left, right)


# Everything below is a finite audit with independent reference products.
def census(limit=65535):
    reference = primes_through(limit)
    locks = Counter()
    stages = 0
    for s, q in enumerate(reference, start=1):
        if q*q >= limit:
            break
        for r in range(s+1, bisect_right(reference, limit//q) + 1):
            p = reference[r-1]
            n = p*q
            target = coordinates(r, s)
            first = previous = None
            final = isqrt(p-1)+1  # ceil(sqrt(p))
            for m in range(1, final+1):
                low, high = stage(n, m)
                stages += 1
                assert all(a <= g <= b for a, g, b in zip(low, target, high))
                if previous is not None:
                    old_low, old_high = previous
                    assert all(x <= a <= b <= y
                               for x, a, b, y in zip(old_low, low, high, old_high))
                if low == high and first is None:
                    first = m
                if p >= 5 and m*m < p-1:
                    assert all(b > g for b, g in zip(high, target))
                previous = low, high
            assert low == target == high
            predicted = 1 if n == 6 else isqrt(p-2) + 1  # ceil(sqrt(p-1))
            assert first == predicted
            locks[first] += 1
    products = sum(locks.values())
    if limit == 65535:
        assert products == 15604
    return dict(limit=limit, products=products, stages=stages,
                nested_transitions=stages-products, guide_enclosures=4*stages,
                first_full_singleton_min=min(locks), first_full_singleton_max=max(locks),
                first_full_singleton_mean=sum(m*v for m, v in locks.items())/products,
                first_full_singleton_distribution=dict(sorted(locks.items())),
                singleton_formula='1 for N=6, otherwise ceil(sqrt(p-1)) for p>q',
                singleton_formula_matches=products)


def trace(directory):
    n = 91
    target = (11, 14, 15, 16)
    samples = rows = 0
    names = ['N', 'mode', 'vertical', 'w', 's', 'm', 'lambda', 'y_below', 'y_above']
    names += [guide+'_'+side for guide in 'LVTR' for side in ('left', 'right')]
    with (directory/'trace.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(names)
        for vertical in (False, True):
            for mode in ('direct', 'cubic'):
                last = None
                for k in range(-3, 9):
                    for tick in range(100):
                        u = F(tick, 100)
                        w = F(2)**(-k)*(1-u/2)
                        f = point(n, w, mode, vertical)
                        assert f.below < n < f.above
                        assert f.s > 0 and 0 <= f.weight <= 1
                        assert all(l <= g-f.s < g < g+f.s <= h
                                   for l, g, h in zip(f.left, target, f.right))
                        if f.m >= 4:
                            assert all(l == g-f.s and h == g+f.s
                                       for l, g, h in zip(f.left, target, f.right))
                        if vertical:
                            mirror = point(n, 1/w, mode, True)
                            assert mirror.left == f.left and mirror.right == f.right
                        if last is not None and not vertical:
                            shrinking = mode == 'direct' or 1 <= tick <= 80
                            assert (f.s < last.s if shrinking else f.s > last.s)
                            for l, x, y, h in zip(last.left, f.left, f.right, last.right):
                                assert (l < x < y < h if shrinking else x < l < h < y)
                        last = f
                        samples += 1
                        if tick in (0, 50, 80, 90):
                            row = [n, mode, int(vertical), w, *f[:5]]
                            row.extend(x for pair in zip(f.left, f.right) for x in pair)
                            writer.writerow(row)
                            rows += 1
    return dict(N=n, target=target, profiles=['direct', 'cubic'],
                vertical_options=[False, True], sampled_frames=samples,
                arm_positions=16*samples, strict_guide_straddles=4*samples,
                trace_rows=rows)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so the assertions are active')
    directory = Path(__file__).resolve().parent
    results = {'census': census(), 'points': trace(directory)}
    (directory/'results.json').write_text(json.dumps(results, indent=2)+'\n')
    print({k:v for k, v in results['census'].items() if 'distribution' not in k})
    print(results['points'])
