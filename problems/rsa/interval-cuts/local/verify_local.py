"""Verify every decisive local certificate without FLINT, LLL or a numerical root solver.
Assumes the distinct odd semiprime promise of the synthetic test generator.
"""
import csv
from pathlib import Path
from math import factorial,prod,isqrt,comb
from statistics import median
from collections import Counter
P=Path(__file__).resolve().parent

def shifted_coeffs(n,d,c,method,weights):
    """Rebuild P(c+Y) by interpolating its t+1 exact values."""
    t=2*d;odd=method!='monomial';full=method=='odd_factorial'
    denom=lambda j:(2**j if odd else 1)*(factorial(j) if full else 1)
    D=denom(t)
    assert len(weights)==t+1 and any(weights)
    def evaluate(x):
        def term(j):
            f=prod(x-(2*i+1)*n for i in range(j)) if odd else x**j
            return f*n**max(d-j,0)*(D//denom(j))
        return sum(a*term(j) for j,a in enumerate(weights))
    differences=[evaluate(c+j) for j in range(t+1)]
    out=[0]*(t+1)
    falling=[1]
    for k in range(t+1):
        delta,rem=divmod(differences[0],factorial(k))
        assert rem==0
        for j,b in enumerate(falling):out[j]+=b*delta
        differences=[y-x for x,y in zip(differences,differences[1:])]
        falling=[y-k*x for x,y in zip(falling+[0],[0]+falling)]
    return D,out

def roots(f,a,b):
    """Exact integer roots via a Taylor exclusion bound and disjoint bisection."""
    s=(a+b)//2;r=b-s
    coeff=[sum(comb(k,j)*f[k]*s**(k-j) for k in range(j,len(f))) for j in range(len(f))]
    if abs(coeff[0])>sum(abs(coeff[j])*r**j for j in range(1,len(f))):return []
    if a==b:return [a]  # the strict exclusion failed with r=0
    return roots(f,a,s)+roots(f,s+1,b)

def certified(n,L,U,d,method,weights):
    t=2*d;c=(L+U)//2;R=U-c
    D,f=shifted_coeffs(n,d,c,method,weights)
    norm2=sum((v*R**k)**2 for k,v in enumerate(f))
    assert 0<(t+1)*norm2<D**2*L**(2*d)
    divs=[c+x for x in roots(f,L-c,U-c) if n%(c+x)==0]
    assert len(divs)<=1
    return norm2,divs

def main():
    if not __debug__:raise RuntimeError('Keep assertions enabled.')
    rows=list(csv.DictReader((P/'lattice_trials.csv').open()))
    assert len(rows)==3360 and len({a['N'] for a in rows})==40
    grouped=Counter()
    for r in rows:
        n,d,L,U,R,q,g=map(int,(r[k] for k in ('N','d','L','U','R','q_reference','guaranteed')))
        method=r['method'];t=2*d;m=t+1
        assert 3<=L<U<=isqrt(n) and U-L==2*R and t*t<n and d in (2,3)
        assert n%q==0 and n%2 and 1<q<isqrt(n)+1 and n.bit_length()==int(r['bits'])
        assert (L<=q<=U)==(r['case']=='inside')
        den=prod((2**j if method!='monomial' else 1)*(factorial(j) if method=='odd_factorial' else 1) for j in range(m))
        det=prod(R**j*n**max(0,d-j) for j in range(m))
        assert g==(m**(2*m)*2**(t*m)*det**4 < den**4*L**(4*d*m))
        if r['status']=='unknown':
            assert not g and not r['combination']
            continue
        norm2,divs=certified(n,L,U,d,method,list(map(int,r['combination'].split())))
        assert norm2==int(r['norm2'])
        assert divs==([q] if L<=q<=U else [])
        assert r['status']==('hit' if divs else 'empty') and int(r['divisor'])==(divs or [0])[0]
        grouped[method]+=1
    for stat in csv.DictReader((P/'lattice_summary.csv').open()):
        a=[r for r in rows if r['method']==stat['method'] and stat['d'] in ('both',r['d']) and stat['scale'] in ('all',r['scale'])]
        assert len(a)==int(stat['trials'])
        for k in ('hit','empty','unknown'):assert sum(r['status']==k for r in a)==int(stat[k])
        assert sum(int(r['guaranteed']) for r in a)==int(stat['proved_bound'])
        assert round(median(int(r['ns']) for r in a)/1000,3)==float(stat['median_us'])
    print('Certificates independently verified',sum(grouped.values()),dict(grouped))
    print('Checked all decision labels, guarantee flags and timing summaries.')
if __name__=='__main__':main()
