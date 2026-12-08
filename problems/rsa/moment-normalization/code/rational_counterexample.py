"""Exact rational audit of the fixed N=2491 false-convergence example.

Integer dyadic endpoints, a Machin enclosure of pi, and Taylor remainders.
No floating-point transcendental library or general factor-search interface.
"""
from fractions import Fraction
import json
from math import factorial, isqrt
from pathlib import Path
import sys
import time
import resource

BITS = 160
SCALE = 1 << BITS
N, B = 2491, 697480


def ceil_div(a, b):
    return -((-a) // b)


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi
        if self.lo > self.hi:
            raise ArithmeticError("Reversed interval")

    @classmethod
    def rational(cls, value):
        value = Fraction(value)
        a, b = value.numerator * SCALE, value.denominator
        return cls(a // b, ceil_div(a, b))

    def __add__(self, other):
        other = coerce(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-coerce(other))

    def __rsub__(self, other):
        return coerce(other) + (-self)

    def __mul__(self, other):
        other = coerce(other)
        p = [self.lo*other.lo, self.lo*other.hi, self.hi*other.lo, self.hi*other.hi]
        return I(min(p) // SCALE, ceil_div(max(p), SCALE))

    __rmul__ = __mul__

    def reciprocal(self):
        if self.lo <= 0 <= self.hi:
            raise ArithmeticError("Division interval contains zero")
        return I(SCALE*SCALE // self.hi, ceil_div(SCALE*SCALE, self.lo))

    def __truediv__(self, other):
        return self * coerce(other).reciprocal()

    def __rtruediv__(self, other):
        return coerce(other) / self

    def square(self):
        low = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return I(low // SCALE, ceil_div(max(self.lo**2, self.hi**2), SCALE))

    def sqrt(self):
        if self.lo < 0:
            raise ArithmeticError("Negative square-root interval")
        a, b = isqrt(self.lo*SCALE), isqrt(self.hi*SCALE)
        return I(a, b + (b*b < self.hi*SCALE))

    def greater(self, rational):
        q = Fraction(rational)
        return self.lo*q.denominator > q.numerator*SCALE

    def less(self, rational):
        q = Fraction(rational)
        return self.hi*q.denominator < q.numerator*SCALE

    def record(self):
        return {"lower_numerator":str(self.lo), "upper_numerator":str(self.hi),
                "denominator":str(SCALE)}


def coerce(value):
    return value if isinstance(value, I) else I.rational(value)


def atan_reciprocal(denominator, terms):
    total = sum((Fraction((-1)**k, (2*k+1)*denominator**(2*k+1))
                 for k in range(terms)), Fraction())
    next_term = Fraction((-1)**terms, (2*terms+1)*denominator**(2*terms+1))
    a, b = sorted((total, total+next_term))
    return I(I.rational(a).lo, I.rational(b).hi)


_pi_started = time.perf_counter()
PI = 16*atan_reciprocal(5,48) - 4*atan_reciprocal(239,16)
PI_BUILD_SECONDS = time.perf_counter()-_pi_started


def trig_pi(value, cosine=False):
    value = coerce(value)
    periods = (value.lo + value.hi + 2*SCALE) // (4*SCALE)
    arg = PI*(value - 2*periods)
    if not arg.greater(-4) or not arg.less(4):
        raise ArithmeticError("Taylor remainder domain exceeded")
    z = arg.square()
    m, offset = 32, 0 if cosine else 1
    polynomial = I.rational(Fraction((-1)**m, factorial(2*m+offset)))
    for k in range(m-1,-1,-1):
        polynomial = polynomial*z + Fraction((-1)**k, factorial(2*k+offset))
    if not cosine:
        polynomial = arg*polynomial
    order = 2*m + (2 if cosine else 3)
    err = I.rational(Fraction(4**order,factorial(order))).hi
    return I(polynomial.lo-err, polynomial.hi+err)


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This fixed certificate accepts no arguments.")
    started, checks = time.perf_counter(), []

    def require(ok, label):
        if ok is not True:
            raise ArithmeticError(label)
        checks.append(label)

    require(N == 47*53 and 47 < 53 < 94, "fixed balanced prime-product witness")
    require(B == 20*N*(N.bit_length()+2), "exact integer temperature")
    t = Fraction(1,5)
    t2 = 2*t/(1-t*t)
    t4 = 2*t2/(1-t2*t2)
    require((t4-Fraction(1,239))/(1+t4/Fraction(239)) == 1,
            "Machin tangent identity in the first-quadrant branch")
    require(PI.greater(Fraction(314159,100000)) and PI.less(Fraction(314160,100000)),
            "rational pi enclosure sanity bound")
    root = I.rational(N).sqrt()
    left = I.rational(Fraction(N,2)).sqrt()
    width = root-left
    xs = [left + Fraction(j,64)*width for j in range(65)]
    setup_done = time.perf_counter()
    energies = [trig_pi(x).square()+trig_pi(N/x).square() for x in xs]
    energies_done = time.perf_counter()
    star = 16
    h_star = xs[star]+N/xs[star]
    require(energies[star].greater(Fraction(2199,50000)), "best energy > 0.04398")
    require(energies[star].less(Fraction(11,250)), "best energy < 0.044")
    require(h_star.greater(Fraction(10290621,100000)), "best H > 102.90621")
    require(h_star.less(Fraction(10290623,100000)), "best H < 102.90623")
    gap = Fraction(171,5000)
    for j in range(65):
        if j != star:
            require((energies[j]-energies[star]).greater(gap), f"node {j} energy gap >0.0342")
    for m in (4,8,16,32,64):
        require(64 % m == 0 and m % 4 == 0, f"grid {m} nested and contains shared node")

    e_lower = sum((Fraction(1,factorial(k)) for k in range(9)), Fraction())
    e_upper = e_lower + Fraction(10,9*factorial(9))
    e_bound = I(I.rational(e_lower).lo, I.rational(e_upper).hi)
    z_floor = 2/(PI*e_bound*I.rational(B).sqrt())
    require(z_floor.greater(Fraction(28,100000)), "true normalizer floor >0.00028")
    exp_partial = sum((Fraction(7,3)**k/factorial(k) for k in range(13)), Fraction())
    require(exp_partial > 10, "exp(7/3)>10 by positive rational Taylor sum")
    require(root.less(50), "sqrt(N)<50")
    require(B*gap > Fraction(7,3)*10004, "relative exponential <10^-10004")
    require(64*2*50 < 10**4, "relative-weight prefactor <10^4")
    require(B*Fraction(2199,50000) > Fraction(7,3)*13003, "normalizer exponential <10^-13003")
    require(3*50 < 10**3, "normalizer prefactor <10^3")
    require(Fraction(10290621,100000)-Fraction(1,10**10000)-Fraction(801,8)
            > Fraction(6953,2500), "grid moment error >2.7812")
    curvature = 4*PI.square()*trig_pi(2*root,True)+2*PI/root*trig_pi(2*root)
    require(energies[-1].greater(Fraction(1559,10000)), "endpoint energy >0.1559")
    require(energies[-1].less(Fraction(156,1000)), "endpoint energy <0.1560")
    require(curvature.greater(33), "endpoint curvature >33")
    require(curvature.less(34), "endpoint curvature <34")
    output = {
        "status":"PASS", "N":N, "B":B, "input_bits":N.bit_length(),
        "scope":"One fixed known-factor diagnostic; no target search.",
        "arithmetic":"Integer dyadic intervals, exact rational Taylor bounds, integer square roots",
        "dyadic_bits":BITS, "external_transcendental_libraries":[],
        "formal_proof_checker_used":False, "node_count":65, "checks_passed":checks,
        "certificate":{
            "pi":PI.record(), "best_x":xs[star].record(), "best_energy":energies[star].record(),
            "best_H":h_star.record(), "normalizer_floor":z_floor.record(),
            "endpoint_curvature":curvature.record(), "energies":[e.record() for e in energies],
        },
        "deductions":{
            "each_grid_to_H_star":"<10^-10000 for m=4,8,16,32,64",
            "pairwise_grid_agreement":"<2*10^-10000",
            "error_from_true_moment":">2.7812 using the finite-moment theorem",
            "grid_normalizers":"<10^-13000", "true_normalizer":">0.00028",
        },
        "wall_seconds":time.perf_counter()-started,
        "cost":{
            "T_build_pi_seconds":PI_BUILD_SECONDS,
            "T_setup_seconds":setup_done-started,
            "T_online_energy_evaluation_seconds":energies_done-setup_done,
            "T_verify_seconds":time.perf_counter()-energies_done,
            "S_index_bytes":0,
            "S_peak_process_RSS_KiB":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "scope":"Fixed certificate only; interpreter startup/import and output serialization excluded from phase timings.",
        },
    }
    Path(__file__).with_name('rational_counterexample_results.json').write_text(
        json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:output[k] for k in ['status','N','B','node_count','wall_seconds']}))
    print('Exact rational checks passed:',len(checks))


if __name__ == '__main__':
    main()
