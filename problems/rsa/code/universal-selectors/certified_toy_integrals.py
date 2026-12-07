"""Bounded toy experiment with interval-certified integral comparisons.

The experiment uses fixed small inputs; helper functions enforce a small-input
cap. The integrator receives N and the prefix endpoint only. Divisibility is
used afterward for validation, never to place quadrature nodes or answer a
query. This is not a speed claim.
"""
from pathlib import Path
from time import perf_counter
import json
from flint import acb, arb, ctx
import flint

RSA_ROOT = Path(__file__).resolve().parents[2]
ROOT = RSA_ROOT/'artifacts'/'universal-selectors'
FIXED_CASES = [(16,1),(16,2),(45,2),(45,3),(91,6),(91,7),
               (97,96),(97,97),(115,4),(115,5),(128,2)]
GROWTH_INPUTS = [91,323,1147,3599]
MAX_N = 4096

def integral_decision(N, B, eval_limit=50000):
    assert type(N) is int and type(B) is int and type(eval_limit) is int
    assert 2<=N<=MAX_N and 1<=B<=N
    assert 1<=eval_limit<=250000
    ctx.prec=max(160,12*N.bit_length()+64)
    beta=4*N*N*N.bit_length()
    calls=0
    def kernel(t, analytic):
        nonlocal calls
        calls+=1
        # The expression is holomorphic away from zero. Its only singular
        # location must be rejected for analytic ball evaluations.
        if t.contains(0):
            return acb("nan")
        energy=t.sin_pi()**2+(N/t).sin_pi()**2
        return (-beta*energy).exp()
    start=perf_counter()
    result=acb.integral(
        kernel,arb(3)/2,arb(2*B+1)/2,
        abs_tol=arb(2)**(-7*N.bit_length()-4),rel_tol=arb(0),
        eval_limit=eval_limit,depth_limit=120,deg_limit=100)
    seconds=perf_counter()-start
    threshold=arb(3)/(2*N**7)
    finite=result.is_finite()
    decision=None
    if finite and result.imag.contains(0):
        if result.real>threshold: decision=True
        elif result.real<threshold: decision=False
    row=dict(N=N,B=B,beta=beta,working_precision_bits=ctx.prec,eval_limit=eval_limit,
             integral_enclosure=str(result),real_radius=str(result.real.rad()),
             finite=finite,imag_contains_zero=result.imag.contains(0),
             certified_decision=decision,callback_evaluations=calls,
             seconds=seconds,
             radius_below_sufficient_tolerance=bool(finite and result.real.rad()<arb(1)/(4*N**7)))
    return decision,row

def locate(N, eval_limit=50000):
    lo,hi=1,N
    trace=[]
    start=perf_counter()
    while hi-lo>1:
        B=(lo+hi)//2
        answer,row=integral_decision(N,B,eval_limit=eval_limit)
        trace.append(row)
        if answer is None:
            return dict(N=N,complete=False,reason="Integral enclosure did not separate the threshold",
                        queries=trace,seconds=perf_counter()-start)
        if answer: hi=B
        else: lo=B
    # Known invariant: predicate false at 1, true at N because N divides N.
    # Enumeration below is a validation check only after the integral search.
    expected=next(d for d in range(2,N+1) if N%d==0)
    assert hi==expected
    return dict(N=N,bits=N.bit_length(),complete=True,least_factor=hi,
                query_count=len(trace),
                callbacks=sum(r["callback_evaluations"] for r in trace),
                seconds=perf_counter()-start,queries=trace,
                all_radii_below_tolerance=all(r["radius_below_sufficient_tolerance"] for r in trace))

if __name__=="__main__":
    fixed=[]
    for N,B in FIXED_CASES:
        answer,row=integral_decision(N,B)
        truth=any(N%d==0 for d in range(2,B+1))
        row["validation_truth"]=truth
        row["correct"]=answer==truth
        fixed.append(row)
    small=[locate(N) for N in range(2,65)]
    growth=[]
    for N in GROWTH_INPUTS:
        row=locate(N)
        growth.append(row)
        print(json.dumps({k:v for k,v in row.items() if k!="queries"}),flush=True)
    payload=dict(title="Certified N-only prefix-integral toy audit",
                 byline="Dom the Developer",python_flint_version=flint.__version__,
                 scope="Fixed examples up to 3599, with interval enclosures; no asymptotic speed claim.",
                 fixed_queries=fixed,all_integers_2_through_64=small,growth_examples=growth)
    (ROOT/"certified-toy-results.json").write_text(json.dumps(payload,indent=2)+"\n")
    summary=dict(fixed_queries=len(fixed),fixed_correct=sum(r["correct"] for r in fixed),
                 small_inputs=len(small),small_complete=sum(r["complete"] for r in small),
                 small_total_seconds=sum(r["seconds"] for r in small),
                 growth=[{k:v for k,v in r.items() if k!="queries"} for r in growth])
    (ROOT/"certified-toy-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2),flush=True)
