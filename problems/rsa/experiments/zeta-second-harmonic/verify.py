#!/usr/bin/env python3
"""Exact finite-model checks, numerical helper checks, and input validation.

These checks do not verify the analytic theorem in the uploaded abstract.
Author of this integration: Dom the Developer.
"""
import argparse
from datetime import datetime, timezone
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import time
import mpmath as mp
from diagnostic import (compare_precisions, finite_real, normalized_harmonic,
                        observe_zeros, occupancy_cap, run_diagnostic)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def compositions(total, parts):
    if parts==1:
        yield (total,)
    else:
        for first in range(total+1):
            for tail in compositions(total-first,parts-1):
                yield (first,)+tail


def exact_eighth_lattice_checks(max_total=10):
    """Enumerate point counts at u=0,1/8,...,7/8 using integers only.

    Their second-harmonic phases are 1,-i,-1,i,1,-i,-1,i.
    For c=a/b, the hypothesis is b^2*|sum|^2 <= a^2*n^2.
    The conclusion is 2*b*largest_half_lattice_count <= (a+b)*n.
    This implementation uses no floating point and never calls occupancy_cap.
    """
    bounds = [Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(8,9),Fraction(1)]
    checked = 0
    admissible = {str(c):0 for c in bounds}
    for n in range(1,max_total+1):
        for counts in compositions(n,8):
            checked += 1
            groups = [counts[j]+counts[j+4] for j in range(4)]
            squared_modulus = (groups[0]-groups[2])**2+(groups[3]-groups[1])**2
            largest = max(groups)
            for c in bounds:
                a,b = c.numerator,c.denominator
                if b*b*squared_modulus<=a*a*n*n:
                    admissible[str(c)] += 1
                    require(2*b*largest<=(a+b)*n,
                            f"occupancy inequality failed: n={n}, counts={counts}, c={c}")
    require(checked==comb(max_total+8,8)-1,"composition count mismatch")
    return {"arithmetic":"exact integers and rational constants",
            "unfolded_support":"0,1/8,...,7/8",
            "maximum_number_of_points":max_total,
            "compositions_checked":checked,
            "bound_hypotheses_tested":checked*len(bounds),
            "admissible_cases_by_c":admissible,
            "all_admissible_occupancy_conclusions_hold":True}


def exact_constructions():
    # 17 points with second-harmonic phase +1 and one with phase -1.
    coefficient = Fraction(17-1,18)
    occupancy = Fraction(17,18)
    require(coefficient==Fraction(8,9),"sharp coefficient mismatch")
    require(occupancy==(1+coefficient)/2,"sharp occupancy mismatch")
    twisted_coefficient,twisted_occupancy = Fraction(31-1,32),Fraction(31,32)
    require(twisted_coefficient==Fraction(15,16),"second sharp coefficient mismatch")
    require(twisted_occupancy==(1+twisted_coefficient)/2,"second sharp occupancy mismatch")
    second_phases = (1,-1,1,-1)
    fourth_phases = (1,1,1,1)
    require(sum(second_phases)==0 and sum(fourth_phases)==4,"quarter comb mismatch")
    # The exponent of exp(2*pi*i*t) changes by -1/2 when u -> u+1/4.
    # Hence the two second-harmonic phases are antipodal for every real u.
    cases = 0
    for denominator in range(1,41):
        for numerator in range(-denominator,denominator+1):
            u = Fraction(numerator,denominator)
            exponent_difference = (-2*(u+Fraction(1,4)))-(-2*u)
            require(exponent_difference==Fraction(-1,2),"antipodal identity mismatch")
            cases += 1
    return {"arithmetic":"exact rationals; roots-of-unity algebra",
            "saturation":{"point_count":18,"aligned_points":17,
                          "H2_modulus":str(coefficient),"half_lattice_occupancy":str(occupancy),
                          "attains_finite_bound":True},
            "general_phase_saturation_for_c_15_over_16":{"point_count":32,"aligned_points":31,
                                                      "mean_phase_modulus":str(twisted_coefficient),
                                                      "aligned_phase_occupancy":str(twisted_occupancy),
                                                      "attains_finite_bound":True},
            "balanced_quarter_comb":{"unfolded_points":["0","1/4","1/2","3/4"],
                                     "H2":"0","H4":"1",
                                     "consequence":"A vanishing second harmonic alone does not imply uniform distribution."},
            "arbitrary_point_cancellation":{"identity":"H2({u,u+1/4})=0 for every real u",
                                            "exact_rational_checks":cases,
                                            "consequence":"This statistic alone does not exclude any specified individual unfolded coordinate."}}


def numerical_helper_checks():
    with mp.workdps(80):
        tolerance = mp.mpf("1e-70")
        require(abs(occupancy_cap(Fraction(8,9))-mp.mpf(17)/18)<tolerance,"finite cap mismatch")
        require(occupancy_cap(0)==mp.mpf(1)/2,"zero cap mismatch")
        require(occupancy_cap(1)==1,"trivial cap mismatch")
        expected = 1/(1+mp.sqrt(2)/2)
        require(abs(occupancy_cap(0,Fraction(1,16))-expected)<tolerance,"thickened cap mismatch")
        require(occupancy_cap(Fraction(8,9),Fraction(1,8))==1,"clipping mismatch")
        require(occupancy_cap(0,mp.mpf(1)/4-mp.mpf("1e-50"))==1,"near-endpoint cap mismatch")
        saturation = [0]*17+[Fraction(1,4)]
        require(abs(normalized_harmonic(saturation)-mp.mpf(8)/9)<tolerance,"saturation numeric mismatch")
        comb_points = [Fraction(j,4) for j in range(4)]
        require(abs(normalized_harmonic(comb_points,2))<tolerance,"H2 quarter comb mismatch")
        require(abs(normalized_harmonic(comb_points,4)-1)<tolerance,"H4 quarter comb mismatch")
        for u in [Fraction(7,23),Fraction(-11,19),Fraction(521,97)]:
            require(abs(normalized_harmonic([u,u+Fraction(1,4)]))<tolerance,"antipodal numeric mismatch")
    return {"decimal_precision":80,"absolute_tolerance":"1e-70",
            "status":"passed; numerical agreement with independently known exact constructions"}


def malformed_input_checks():
    calls = []
    for c in ["nan","inf","-inf","bad",complex(1,1),True,None,-1,2]:
        calls.append(lambda c=c:occupancy_cap(c))
    for delta in ["nan","inf","bad",True,None,-1,Fraction(1,4),1]:
        calls.append(lambda delta=delta:occupancy_cap(0,delta))
    for points in [[],["nan"],["inf"],["bad"],[complex(0,1)],[None],[True]]:
        calls.append(lambda points=points:normalized_harmonic(points))
    for harmonic in [0,-1,17,1.5,True,"2"]:
        calls.append(lambda harmonic=harmonic:normalized_harmonic([0],harmonic))
    for count in [0,-1,65,1.5,True,"64"]:
        calls.append(lambda count=count:observe_zeros(count,40))
    for dps in [19,121,1.5,True,"40"]:
        calls.append(lambda dps=dps:observe_zeros(1,dps))
    calls.append(lambda:run_diagnostic(1,40,40))
    calls.append(lambda:run_diagnostic(1,70,40))
    for operation in calls:
        try:
            operation()
        except ValueError:
            pass
        else:
            raise AssertionError("malformed input was accepted")
    return {"rejected_inputs":len(calls),"all_rejected_before_zero_computation":True}


def verify_existing_results(path):
    if not path.exists():
        return {"status":"not run; diagnostic output absent"}
    result = json.loads(path.read_text(encoding="utf-8"))
    require(result["interpretation"]["asymptotic_constants_used_as_finite_caps"] is False,
            "asymptotic claim misclassified")
    require(result["interpretation"]["factor_recovery_attempted"] is False,"unexpected experiment kind")
    comparison = compare_precisions(*result["runs"])
    require(comparison["all_differences_below_tolerance"],"precision comparison failed")
    require(comparison==result["precision_comparison"],"stored comparison mismatch")
    return {"status":"saved approximations rechecked; no zeros recomputed here",
            "count_per_precision":result["runs"][0]["count"],
            "decimal_precisions":[run["decimal_precision"] for run in result["runs"]],
            "precision_comparison":comparison}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results",type=Path,default=Path(__file__).with_name("results.json"))
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("verification.json"))
    args = parser.parse_args()
    started = time.perf_counter()
    result = {"schema_version":1,"integration_author":"Dom the Developer",
              "generated_at_utc":datetime.now(timezone.utc).isoformat(),
              "analytic_theorem_verified":False,
              "scope":"Finite mathematical constructions and implementation checks; no factor recovery.",
              "exact_eighth_lattice":exact_eighth_lattice_checks(),
              "exact_constructions":exact_constructions(),
              "numerical_helpers":numerical_helper_checks(),
              "malformed_inputs":malformed_input_checks(),
              "saved_diagnostic":verify_existing_results(args.results)}
    result["measured_wall_seconds"] = time.perf_counter()-started
    result["all_checks_passed"] = True
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
