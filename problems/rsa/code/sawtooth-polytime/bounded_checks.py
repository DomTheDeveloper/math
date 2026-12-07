"""Dom the Developer. Bounded prefix checks: N<=4096, B<=64.
Binary64 illustrations of exact theorems, not interval certificates or a solver.
"""
from pathlib import Path
from fractions import Fraction
import hashlib, json, math, platform, time
ROOT = Path(__file__).resolve().parent
PREFIXES = (2,3,5,8,13,21,34,55,64)

def bounded_filter(n,b):
    if not (2<=n<=4096 and 2<=b<=min(n,64)):
        raise ValueError('Educational domain: N<=4096, B<=64.')
    r, power = 0, 1
    while power < 8*(b-1):
        r, power = r+1, power*4
    terms, noise = [], []
    for k in range(2,b+1):
        a = n%k
        if a == 0:
            terms.append(1.0)
        else:
            num = math.sin(math.pi*((b*a)%k)/k)
            den = b*math.sin(math.pi*a/k)
            v = (num/den)**(2*r)
            terms.append(v)
            noise.append(v)
    boolean=1.0-math.prod(1.0-x for x in terms)
    return math.fsum(terms),math.fsum(noise),r,(b-1)/power,boolean

def main():
    start=time.perf_counter()
    # Small exact tables for an independent Ramanujan-identity check.
    mu=[0]*65; mu[1]=1
    for m in range(2,65):
        mu[m]=-sum(mu[d] for d in range(1,m) if m%d==0)
    harmonic=[Fraction(0)]
    for k in range(1,65): harmonic.append(harmonic[-1]+Fraction(1,k))
    ramanujan={d:[sum(e*mu[d//e] for e in range(1,d+1)
                   if d%e==0 and a%e==0) for a in range(d)] for d in range(2,65)}
    setup_seconds=time.perf_counter()-start
    queries=terms=yes=no=0
    worst=None
    digest=hashlib.sha256()
    selected=[]
    for n in range(2,4097):
        for b in PREFIXES:
            if b>n: continue
            v,e,r,bound,boolean=bounded_filter(n,b)
            d=sum(n%k==0 for k in range(2,b+1))
            assert -1e-12<=v-d<=bound+1e-12 and e<=bound+1e-12 and bound<=1/8
            assert (v>0.5)==(d>0) and round(v)==d
            assert (boolean>0.5)==(d>0)
            assert abs(boolean-1)<1e-12 if d else -1e-12<=boolean<=1/8+1e-12
            extracted=harmonic[b]-1+sum((harmonic[b//j]*ramanujan[j][n%j]/j
                                        for j in range(2,b+1)),Fraction(0))
            assert extracted==d
            queries+=1; terms+=b-1; yes+=d>0; no+=d==0
            row=dict(N=n,B=b,r=r,count=d,value=v,leakage=e,bound=bound,boolean=boolean)
            digest.update((json.dumps(row,sort_keys=True)+'\n').encode())
            if worst is None or e>worst['leakage']: worst=row
            if n in (91,323,1147,3599,3973,3991,4087,4093,4096): selected.append(row)
    elapsed=time.perf_counter()-start
    pairs=[]
    for n,p,q in [(91,13,7),(323,19,17),(1147,37,31),(3599,61,59),(4087,67,61),(3973,137,29),(3991,307,13)]:
        assert p*q==n and (p+q)%2==0
        a=math.isqrt(n); a+=a*a<n
        pairs.append(dict(N=n,p=p,q=q,ceil_sqrt=a,midpoint=(p+q)//2,
                          first_square=math.isqrt(a*a-n)**2==a*a-n,increments=(p+q)//2-a))
    data=dict(author='Dom the Developer',limits=dict(N_max=4096,B_max=64),
              queries=queries,terms=terms,true_prefixes=yes,false_prefixes=no,mismatches=0,
              exact_ramanujan_checks=queries,boolean_filter_checks=queries,setup_seconds=setup_seconds,
              prefixes=PREFIXES,elapsed_seconds=elapsed,python=platform.python_version(),
              precision='Filters: binary64 with exact residues, not interval certification. Ramanujan transform: exact Fraction arithmetic for B<=64.',
              worst=worst,selected=selected,supplied_pair_audit=pairs,
              source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              all_rows_sha256=digest.hexdigest())
    (ROOT/'bounded-checks.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k!='selected'},indent=2))

if __name__=='__main__': main()
