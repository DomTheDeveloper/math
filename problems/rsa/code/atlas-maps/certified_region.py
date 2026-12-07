"""Sound region/empty decisions using checked Coppersmith certificates.

Unknown is not empty. Every certified polynomial is an integer combination
of the triangular lattice rows and has scaled L1 norm < lo**m. Therefore it
vanishes at every offset of a divisor in the requested interval. A constant
common gcd, or a completely decoded linear squarefree gcd, proves emptiness.
Higher-degree unresolved gcds yield unknown, never a negative certificate.
"""
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "residue-lifts"))
import lattice_recovery as L


def _trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def _divrem(a, b):
    a = _trim(list(map(Fraction, a)))
    b = _trim(list(map(Fraction, b)))
    if not b:
        raise ZeroDivisionError
    q = [Fraction(0)] * max(0, len(a) - len(b) + 1)
    while a and len(a) >= len(b):
        k = len(a) - len(b)
        q[k] = a[-1] / b[-1]
        for j, v in enumerate(b):
            a[j + k] -= q[k] * v
        _trim(a)
    return _trim(q), a


def _gcd(a, b):
    a, b = _trim(list(map(Fraction, a))), _trim(list(map(Fraction, b)))
    while b:
        a, b = b, _divrem(a, b)[1]
    return [v / a[-1] for v in a] if a else []


def _basis(n, center, radius, m):
    dim = 2 * m + 1
    return [[comb(i, j) * center**(i-j) * radius**j * n**max(0, m-i)
             if j <= i else 0 for j in range(dim)] for i in range(dim)]


def _member(row, basis):
    """Exact back substitution in the lower triangular row basis."""
    if len(row) != len(basis) or not all(isinstance(v, int) for v in row):
        return False
    r = list(row)
    for i in range(len(r)-1, -1, -1):
        q, rem = divmod(r[i], basis[i][i])
        if rem:
            return False
        for j in range(i+1):
            r[j] -= q * basis[i][j]
    return not any(r)


def _certificates(basis, reduced, radius, lower, m):
    result = []
    for row in reduced:
        if not any(row) or sum(abs(v) for v in row) >= lower**m:
            continue
        if not _member(row, basis):
            continue
        if any(v % radius**j for j, v in enumerate(row)):
            continue
        result.append(_trim([v // radius**j for j, v in enumerate(row)]))
    return result


def _in_region(n, lo, hi, candidate):
    g = gcd(n, candidate)
    if 1 < g < n:
        for d in (g, n//g):
            if lo <= d <= hi:
                return d
    return None


def region_oracle(n, lo, hi, *, m=6):
    """Return found (verified divisor in [lo,hi]), empty, or unknown.

    No finite-dimensional success bound is inferred merely from width.
    The final optional heuristic can return a verified factor, not empty.
    """
    if not (2 <= lo <= hi < n and m >= 1):
        return 'unknown', None
    if hi - lo <= 1 << 16:
        for d in range(lo, hi+1):
            if n % d == 0:
                return 'found', d
        return 'empty', None
    center = (lo + hi)//2
    radius = max(center-lo, hi-center)
    d = _in_region(n, lo, hi, center)
    if d is not None:
        return 'found', d
    basis = _basis(n, center, radius, m)
    reduced = L.lll(basis)
    certs = _certificates(basis, reduced, radius, lo, m)
    if certs:
        g = certs[0]
        for h in certs[1:]:
            g = _gcd(g, h)
            if len(g) == 1:
                return 'empty', None
        if len(g) == 1:
            return 'empty', None
        derivative = [i*g[i] for i in range(1, len(g))]
        repeated = _gcd(g, derivative)
        g, rem = _divrem(g, repeated)
        if rem:
            return 'unknown', None
        if len(g) == 2:
            z = -g[0]/g[1]
            if z.denominator == 1:
                d = center + int(z)
                if lo <= d <= hi and n % d == 0:
                    return 'found', d
            return 'empty', None
    # Preserve opportunistic recovery, but never turn heuristic failure into empty.
    rows = sorted(reduced, key=lambda r: sum(v*v for v in r))[:3]
    polys = [_trim([Fraction(v//radius**j) for j,v in enumerate(row)])
             for row in rows if any(row) and all(v % radius**j == 0 for j,v in enumerate(row))]
    if polys:
        z = L._integer_root(polys, radius)
        if z is not None:
            d = _in_region(n, lo, hi, center + z)
            if d is not None:
                return 'found', d
    return 'unknown', None
