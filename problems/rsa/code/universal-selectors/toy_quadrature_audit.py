"""Fixed toy examples: ordinary adaptive quadrature is not a certificate."""
from pathlib import Path
from math import sin, pi, exp
import json, warnings, scipy
from scipy.integrate import quad, IntegrationWarning
RSA_ROOT = Path(__file__).resolve().parents[2]
ROOT = RSA_ROOT/'artifacts'/'universal-selectors'
CASES = [(16,1),(16,2),(45,2),(45,3),(91,6),(91,7),
         (97,96),(97,97),(115,4),(115,5),(128,2)]

def one_case(N,B):
    assert N<=128 and 1<=B<=N
    beta=4*N*N*N.bit_length()
    tol=1/(4*N**7)
    threshold=3/(2*N**7)
    calls=0
    def integrand(t):
        nonlocal calls
        calls+=1
        return exp(-beta*(sin(pi*t)**2+sin(pi*N/t)**2))
    with warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter("always",IntegrationWarning)
        value,error=quad(integrand,1.5,B+.5,epsabs=tol,epsrel=1e-10,limit=300)
    truth=any(N%d==0 for d in range(2,B+1))
    return dict(N=N,B=B,beta=beta,requested_absolute_error=tol,
                theorem_threshold=threshold,returned_integral=value,
                reported_error_estimate=error,integrand_calls=calls,
                exact_divisor_exists=truth,numerical_decision=value>threshold,
                classification_correct=truth==(value>threshold),
                reported_error_below_requested=error<=tol,
                warnings=[str(w.message) for w in seen])

def reference_decoder(limit=512):
    maximum=0
    for N in range(2,limit+1):
        expected=next(d for d in range(2,N+1) if N%d==0)
        lo,hi,queries=1,N,0
        while hi-lo>1:
            mid=(lo+hi)//2
            queries+=1
            # Disclosed exhaustive arithmetic oracle; not quadrature.
            if any(N%d==0 for d in range(2,mid+1)): hi=mid
            else: lo=mid
        assert hi==expected
        maximum=max(maximum,queries)
    return dict(inputs=limit-1,max_N=limit,max_queries=maximum,
                all_correct=True,oracle="Enumerated divisibility, for decoder validation only.")

if __name__=="__main__":
    rows=[one_case(N,B) for N,B in CASES]
    result=dict(title="Universal prefix integral: bounded numerical audit",
                byline="Dom the Developer",scipy_version=scipy.__version__,
                scope="Fixed toy inputs; reported integration errors are not certified.",
                quadrature_cases=rows,
                failed_classifications=sum(not r["classification_correct"] for r in rows),
                exact_decoder_check=reference_decoder())
    (ROOT/"toy-quadrature-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
