"""Local window experiment on seeded 32-96 bit synthetic products. Python 3.10+, python-flint.
The oracle receives N, interval endpoints, order and choice of basis. The generator
uses scoring factors to position test windows, so these trials are not blind global solves.
"""
import csv, math, random
from pathlib import Path
from time import perf_counter_ns
from statistics import median
from flint import fmpz, fmpz_mat, fmpz_poly
P=Path(__file__).resolve().parent
METHODS=('monomial','odd','odd_factorial')
SCALES=(1,2,4,8,16,32,64)  # Twice the actual scale on the monomial guarantee.

def proof(n,L,U,d,method):
    """Return a certificate or 'unknown'. No reference factors are passed in."""
    t=2*d; m=t+1; c=(L+U)//2; R=U-c
    assert 3<=L<U<=math.isqrt(n) and R>0 and t*t<n and n.bit_length()<=96
    odd=method!='monomial'; full=method=='odd_factorial'
    D=(2**t if odd else 1)*(math.factorial(t) if full else 1)
    powers=[R**k for k in range(m)]
    # At row j, f is the product of the first j monic linear factors at x=c+u.
    f=[1]; rows=[]
    for j in range(m):
        den=(2**j if odd else 1)*(math.factorial(j) if full else 1)
        scale=(D//den)*n**max(d-j,0)
        rows.append([scale*a*r for a,r in zip(f,powers)]+[0]*(t-j))
        w=c-((2*j+1)*n if odd else 0)
        f=[w*a+b for a,b in zip(f+[0],[0]+f)]
    reduced,transform=fmpz_mat(rows).lll(transform=True,delta=.99,eta=.51,gram='exact')
    vectors=[[int(x) for x in row] for row in reduced.tolist()]
    value,j=min((sum(x*x for x in v),j) for j,v in enumerate(vectors))
    assert value>0
    if m*value>=D**2*L**(2*d):
        return 'unknown',0,value,''
    # Isolate integer OFFSETS u in P(c+u), not the generally rational u/R.
    v=vectors[j]
    assert all(x%r==0 for x,r in zip(v,powers))
    pol=fmpz_poly([x//r for x,r in zip(v,powers)])
    roots=[c+int(u) for u,_ in pol.roots() if L<=c+int(u)<=U]
    found=[x for x in roots if n%x==0]
    assert len(found)<=1
    coeff=' '.join(str(transform[j,k]) for k in range(m))
    return ('hit' if found else 'empty'), (found or [0])[0], value,coeff

def guarantee(n,L,R,d,method):
    # Raise the LLL inequality to an integer power. D cancels exactly.
    t=2*d;m=t+1;A=t*m//2
    den=(2**A if method!='monomial' else 1)
    if method=='odd_factorial':den*=math.prod(math.factorial(i) for i in range(1,m))
    return m**(2*m)*2**(t*m)*(R**A*n**(d*(d+1)//2))**4 < den**4*L**(4*d*m)

def size(n,d):
    L0=math.isqrt(n//2)
    a=0;b=L0
    while b>a+1:
        r=(a+b)//2
        if guarantee(n,L0,r,d,'monomial'):a=r
        else:b=r
    return a

def synthetic():
    primes=random.Random(8819219)
    windows=random.Random(9170221)
    for bits in (32,48,64,80,96):
        def prime():
            while True:
                a=primes.getrandbits(bits//2)|(1<<(bits//2-1))|1
                if fmpz(a).is_prime():return a
        seen=set()
        while len(seen)<8:
            q,p=sorted((prime(),prime()));n=p*q
            if p==q or n.bit_length()!=bits or n in seen:continue
            seen.add(n)
            for d in (2,3):
                unit=size(n,d)
                assert unit>=2
                for twice in SCALES:
                    R=unit*twice//2
                    # Random position in an inclusive window containing q. Enforce U <= sqrt(N).
                    top=math.isqrt(n)
                    left=q-windows.randint(max(0,q+2*R-top),2*R)
                    gap=windows.randint(1,2*R+1)
                    high_side=q+gap+2*R<=top and windows.getrandbits(1)
                    miss=q+gap if high_side else q-gap-2*R
                    for case,L in [('inside',left),('outside',miss)]:
                        yield (bits,n,q,case,L,L+2*R,d,twice)

def store(name,rows):
    with (P/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

def run():
    r=random.Random(29311);rows=[]
    for bits,n,q,case,L,U,d,twice in synthetic():
        R=(U-L)//2
        assert (L<=q<=U)==(case=='inside')
        methods=list(METHODS);r.shuffle(methods)
        for method in methods:
            before=perf_counter_ns()
            status,divisor,norm2,combination=proof(n,L,U,d,method)
            elapsed=perf_counter_ns()-before
            bound=guarantee(n,L,R,d,method)
            assert not bound or status!='unknown'
            assert status=='unknown' or (case=='inside' and status=='hit' and divisor==q) or (case=='outside' and status=='empty')
            rows.append(dict(bits=bits,N=n,L=L,U=U,R=R,d=d,scale=twice/2,case=case,
                   method=method,guaranteed=int(bound),status=status,divisor=divisor,
                   norm2=norm2,combination=combination,ns=elapsed,q_reference=q))
    store('lattice_trials.csv',rows)
    summary=[]
    for d in (0,2,3):
        for s in [0]+[k/2 for k in SCALES]:
            for method in METHODS:
                a=[h for h in rows if (not d or h['d']==d) and (not s or h['scale']==s) and h['method']==method]
                summary.append(dict(d=d or 'both',scale=s or 'all',method=method,trials=len(a),
                    proved_bound=sum(h['guaranteed'] for h in a),
                    hit=sum(h['status']=='hit' for h in a),empty=sum(h['status']=='empty' for h in a),
                    unknown=sum(h['status']=='unknown' for h in a),
                    median_us=round(median(h['ns'] for h in a)/1000,3)))
    store('lattice_summary.csv',summary)
    for line in summary[:3]:print(line)
if __name__=='__main__':run()
