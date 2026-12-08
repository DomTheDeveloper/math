"""Supplemental fixed arithmetic checks by Dom the Developer.

This independently checks dyadic enclosure operations against exact fractions.
It is a bounded diagnostic, not a proof of the interpreter or interval module.
"""
from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path
import sys

if len(sys.argv) != 1:
    raise SystemExit("This bounded arithmetic audit accepts no arguments.")
source = Path(__file__).with_name("rational_counterexample.py")
spec = importlib.util.spec_from_file_location("fixed_rational_source", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
scale = module.SCALE


def bounds(value):
    return F(value.lo, scale), F(value.hi, scale)


def require(condition):
    global checks
    if not condition:
        raise ArithmeticError("Exact enclosure comparison failed")
    checks += 1


checks = 0
pairs = [(F(-5,2),F(-3,2)), (F(-1),F(-1)), (F(-2,3),F(-1,7)),
         (F(-1,3),F(0)), (F(-1,7),F(2,3)), (F(0),F(0)),
         (F(0),F(1,7)), (F(1,7),F(2,3)), (F(1),F(1)),
         (F(3,2),F(5,2)), (F(3),F(4))]
intervals = [module.I(module.I.rational(a).lo, module.I.rational(b).hi)
             for a,b in pairs]
for interval in intervals:
    a,b = bounds(interval)
    lo,hi = bounds(interval.square())
    exact_min = F(0) if a <= 0 <= b else min(a*a,b*b)
    require(lo <= exact_min and hi >= max(a*a,b*b))
    lo,hi = bounds(-interval)
    require(lo <= -b and hi >= -a)
    if not a <= 0 <= b:
        lo,hi = bounds(interval.reciprocal())
        require(lo <= 1/b and hi >= 1/a)
    if a >= 0:
        lo,hi = bounds(interval.sqrt())
        require(lo >= 0 and lo*lo <= a and hi*hi >= b)
    for other in intervals:
        c,d = bounds(other)
        lo,hi = bounds(interval+other)
        require(lo <= a+c and hi >= b+d)
        lo,hi = bounds(interval-other)
        require(lo <= a-d and hi >= b-c)
        values = [a*c,a*d,b*c,b*d]
        lo,hi = bounds(interval*other)
        require(lo <= min(values) and hi >= max(values))
        if not c <= 0 <= d:
            values = [a/c,a/d,b/c,b/d]
            lo,hi = bounds(interval/other)
            require(lo <= min(values) and hi >= max(values))
for value,cosine,expected in [(F(0),False,0),(F(1,2),False,1),
                             (F(1),False,0),(F(3,2),False,-1),
                             (F(-1,2),False,-1),(F(0),True,1),
                             (F(1),True,-1),(F(2),True,1)]:
    lo,hi = bounds(module.trig_pi(value,cosine))
    require(lo <= expected <= hi)
require(0 < 4*(F(1,5)-F(1,3*5**3))-F(1,239) < F(4,5) < 1)
if checks != 484:
    raise ArithmeticError("Unexpected bounded check count")
print(json.dumps({"status":"PASS", "fixed_exact_checks":checks,
                  "scope":"Arithmetic endpoints and exact known values only",
                  "formal_verification":False, "large_modulus_trials":0}, indent=2))
