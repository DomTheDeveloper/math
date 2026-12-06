#!/usr/bin/env python3
"""Bounded, descriptive zeta-zero statistics. Author: Dom the Developer.

No factor-recovery interface. The asymptotic 8/9+o(1) and 15/16+o(1)
claims are not finite-sample acceptance thresholds. Computed zeros and
statistics are approximations, not interval certificates or proofs.
"""
import argparse
from datetime import datetime, timezone
from fractions import Fraction
import json
from pathlib import Path
import platform
import resource
import sys
import time
import mpmath as mp

FIXED_TWISTS = ("0.5", "1", "2")


def bounded_integer(value, name, low, high):
    if isinstance(value, bool) or not isinstance(value, int) or not low <= value <= high:
        raise ValueError(f"{name} must be an integer in [{low}, {high}]")
    return value


def finite_real(value, name):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a finite real number")
    try:
        number = (mp.mpf(value.numerator) / value.denominator
                  if isinstance(value, Fraction) else mp.mpf(value))
    except (ValueError, TypeError, OverflowError) as exc:
        raise ValueError(f"{name} must be a finite real number") from exc
    if not mp.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


def occupancy_cap(c, delta=0):
    """Approximate min(1,(1+c)/(1+cos(4*pi*delta))) at current precision.

    Required assumption: the ACTUAL FINITE normalized second-harmonic modulus
    is <= caller-supplied c in [0,1]. The cap bounds occupancy within distance
    delta of any fixed half-lattice a+(1/2)Z, for 0<=delta<1/4.
    At delta=0 the exact mathematical formula is (1+c)/2. This numerical helper
    is not an interval certificate. An asymptotic constant alone does not
    establish the finite input c required here.
    """
    c, delta = finite_real(c, "c"), finite_real(delta, "delta")
    if not 0 <= c <= 1 or not 0 <= delta < mp.mpf(1)/4:
        raise ValueError("require c in [0,1] and delta in [0,1/4)")
    cosine = mp.cos(4*mp.pi*delta)
    if cosine <= c:
        return mp.mpf(1)
    return (1+c)/(1+cosine)


def normalized_harmonic(unfolded, harmonic=2):
    """Approximate mean exp(-2*pi*i*harmonic*u) on finite unfolded points."""
    bounded_integer(harmonic, "harmonic", 1, 16)
    points = [finite_real(u, "unfolded point") for u in unfolded]
    if not points:
        raise ValueError("at least one unfolded point is required")
    return mp.fsum(mp.exp(-2*mp.j*mp.pi*harmonic*u) for u in points)/len(points)


def number(value, digits):
    return mp.nstr(value, n=digits, strip_zeros=False)


def complex_record(value, digits):
    return {"real": number(mp.re(value), digits), "imag": number(mp.im(value), digits),
            "modulus": number(abs(value), digits)}


def observe_zeros(count, dps):
    bounded_integer(count, "count", 1, 64)
    bounded_integer(dps, "dps", 20, 120)
    started = time.perf_counter()
    with mp.workdps(dps):
        t = time.perf_counter()
        gammas = [mp.im(mp.zetazero(n)) for n in range(1, count+1)]
        build_seconds = time.perf_counter()-t
        if any(not mp.isfinite(g) or g<=0 for g in gammas):
            raise RuntimeError("invalid zero ordinate")
        if any(a>=b for a,b in zip(gammas,gammas[1:])):
            raise RuntimeError("zero ordinates are not increasing")
        t = time.perf_counter()
        phases = [mp.exp(-4*mp.j*mp.siegeltheta(g)) for g in gammas]
        setup_seconds = time.perf_counter()-t
        t = time.perf_counter()
        twists = {}
        for x in FIXED_TWISTS:
            value = mp.fsum(z*mp.exp(mp.j*g*mp.log(mp.mpf(x)))
                            for z,g in zip(phases,gammas))/count
            twists[x] = complex_record(value,dps)
        online_seconds = time.perf_counter()-t
        result = {
            "count":count,"decimal_precision":dps,
            "zero_method":"mpmath.zetazero(n), n=1..count",
            "theta_method":"mpmath.siegeltheta(gamma)",
            "status":"approximate descriptive observations; no analytic theorem certified",
            "expression":"mean(exp(-4*i*theta(gamma))*exp(i*gamma*log(x)))",
            "zero_ordinates":[number(g,dps) for g in gammas],
            "fixed_x_twists":twists,
            "cost_seconds":{"T_build":build_seconds,"T_setup":setup_seconds,
                            "T_online":online_seconds,"T_verify":None,
                            "first_answer_all_three_twists":time.perf_counter()-started},
            "cost_scope":"Fresh zeros each run. Build=zeros; setup=theta/phases; online=three fixed-twist sums. No saved index reused. Reusing phases for these three sums shares build/setup; online time is for all three.",
            "storage_bytes":{"S_index":0,"S_peak":None},
            "storage_scope":"No persistent lookup index. Working memory is included only in process peak RSS at top level.",
        }
    return result


def compare_precisions(low, high):
    if low["count"]!=high["count"] or low["decimal_precision"]>=high["decimal_precision"]:
        raise ValueError("comparison requires equal counts and increasing precision")
    with mp.workdps(high["decimal_precision"]+10):
        gd = [abs(mp.mpf(a)-mp.mpf(b)) for a,b in zip(low["zero_ordinates"],high["zero_ordinates"])]
        cd = {}
        for x in FIXED_TWISTS:
            a,b = low["fixed_x_twists"][x],high["fixed_x_twists"][x]
            cd[x] = abs(mp.mpc(a["real"],a["imag"])-mp.mpc(b["real"],b["imag"]))
        tolerance = mp.power(10,-(low["decimal_precision"]-8))
        return {"status":"numerical repeatability, not interval certification",
                "maximum_ordinate_absolute_difference":number(max(gd),15),
                "coefficient_absolute_differences":{x:number(v,15) for x,v in cd.items()},
                "comparison_tolerance":number(tolerance,15),
                "all_differences_below_tolerance":bool(max(gd+list(cd.values()))<tolerance)}


def run_diagnostic(count=64, low_dps=40, high_dps=70):
    bounded_integer(count,"count",1,64)
    bounded_integer(low_dps,"low_dps",20,120)
    bounded_integer(high_dps,"high_dps",20,120)
    if high_dps<=low_dps:
        raise ValueError("high_dps must exceed low_dps")
    started = time.perf_counter()
    low,high = observe_zeros(count,low_dps),observe_zeros(count,high_dps)
    t = time.perf_counter()
    comparison = compare_precisions(low,high)
    comparison_seconds = time.perf_counter()-t
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = int(peak if sys.platform=="darwin" else peak*1024)
    return {"schema_version":1,"integration_author":"Dom the Developer",
            "generated_at_utc":datetime.now(timezone.utc).isoformat(),
            "python_version":platform.python_version(),"mpmath_version":mp.__version__,
            "experiment_kind":"bounded non-factoring spectral diagnostic",
            "source_status":"uploaded abstract only; full manuscript and proof unverified",
            "analytic_assumptions_from_abstract":["RH","GRH for Dirichlet L-functions"],
            "interpretation":{"finite_theorem_test_performed":False,
                              "asymptotic_constants_used_as_finite_caps":False,
                              "factor_recovery_attempted":False,"rsa_target_accepted":False,
                              "note":"Finite-prefix values neither prove nor refute the asymptotic claims."},
            "runs":[low,high],"precision_comparison":comparison,
            "comparison_wall_seconds":comparison_seconds,
            "total_measured_wall_seconds":time.perf_counter()-started,
            "cost_scope":"The second run recomputes all zeros. Its full cost plus comparison is the repeatability-check cost; comparison_wall_seconds alone excludes this recomputation.",
            "cost_ledger":{"T_build":low["cost_seconds"]["T_build"],
                           "T_setup":low["cost_seconds"]["T_setup"],
                           "T_online":low["cost_seconds"]["T_online"],
                           "T_verify":high["cost_seconds"]["first_answer_all_three_twists"]+comparison_seconds,
                           "S_index":0,"S_peak":peak_bytes,
                           "time_unit":"seconds","space_unit":"bytes",
                           "scope":"First-run phases and three sums; verification includes the complete independent higher-precision run plus comparison. S_peak is whole-process RSS. Exact-model verification.py cost is separate."},
            "first_answer_seconds":low["cost_seconds"]["first_answer_all_three_twists"],
            "amortized_build_setup_seconds_per_fixed_twist":(low["cost_seconds"]["T_build"]+low["cost_seconds"]["T_setup"])/len(FIXED_TWISTS),
            "reuse_scope":"Each run shares its own zeros/phases among three fixed twists only. No cross-run cache, external index, or uncounted zero precomputation.",
            "process_peak_rss_bytes":peak_bytes,
            "peak_scope":"Entire process high-water RSS, including interpreter and both runs; not an isolated per-run allocation measurement."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count",type=int,default=64)
    parser.add_argument("--low-dps",type=int,default=40)
    parser.add_argument("--high-dps",type=int,default=70)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("results.json"))
    args = parser.parse_args()
    try:
        result = run_diagnostic(args.count,args.low_dps,args.high_dps)
    except ValueError as exc:
        parser.error(str(exc))
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(args.output),"count":args.count,
                      "precision_comparison":result["precision_comparison"],
                      "total_measured_wall_seconds":result["total_measured_wall_seconds"]},indent=2))


if __name__=="__main__":
    main()
