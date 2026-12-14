"""Independent sieve, synthetic product checks, and exact diagnostics."""
from semiprimes import *
import csv,json,random
from pathlib import Path
root=Path(__file__).resolve().parent
def sieve(L):
    spf=list(range(L+1))
    for d in range(2,isqrt(L)+1):
        if spf[d]==d:
            for k in range(d*d,L+1,d):
                if spf[k]==k:
                    spf[k]=d
    return spf
def old(n,ps):
    if n<4:return None
    m=1
    for r in ps:
        m*=r
        if m.bit_length()>=(4*n.bit_length()+4)//5:break
    lo=isqrt(4*n-1)+1
    hi=isqrt(9*n//2)
    c=(lo+hi)//2
    R=(hi-lo+1)//2
    u,v=(n+1-c)%m,m
    y=c+u
    a,b,d,e=0,1,1,0
    while v:
        k,w=divmod(u,v)
        u,v=v,w
        a,b=b,k*b+a
        d,e=e,k*e+d
        if 2*R*e*e>=m:break
        if m%e==0:
            S=y-b*(m//e)
            if lo<=S<=hi:
                t=check_sum(n,S)
                if t:return t
    return None

def small(ps,spf):
    pairs=balanced=old_hits=new_hits=all_hits=parity_only=cf_only=0
    for n in range(1,65537):
        v=n;truth=[]
        while v>1:
            truth.append(spf[v])
            v//=spf[v]
        assert truth==factor(n)
        if len(truth)!=2:continue
        p,q=truth
        if p==2 or p==q:continue
        pairs+=1
        a=old(n,ps)
        b=quick_split(n)
        assert not a or b
        assert split_semiprime(n)==(p,q)
        all_hits+=bool(b)
        if q<=2*p:
            balanced+=1
            cf=quick_split(n,parity=False)
            lo=isqrt(4*n-1)+1
            first=bool(p+q==lo+(n+1-lo)%4)
            parity_only+=first
            cf_only+=bool(cf)
            assert bool(b)==bool(first or cf)
            old_hits+=bool(a)
            new_hits+=bool(b)
    print('Verified 65536/65536 integers by independent smallest-prime-factor sieve.')
    print('Odd distinct semiprimes, all ratios:',all_hits,'quick recoveries of',pairs)
    print('Balanced subset:',balanced,'old:',old_hits,'first parity sum:',parity_only,'uncut fractions alone:',cf_only,'combined:',new_hits)
def poly():
    rng=random.Random(712023)
    for _ in range(120):
        n=rng.randrange(3,1<<86)
        f=[rng.randrange(n) for i in range(rng.randint(10,390))]
        xs=[rng.randrange(n) for i in range(rng.randint(3,256))]
        direct=[]
        for x in xs:
            r=0
            for k in reversed(f):r=(r*x+k)%n
            direct.append(r)
        assert values(f,xs,n)==direct
    print('120 polynomial evaluations agree with direct Horner evaluation.')
    for n in (1000003*1000033,1000003*1000003,1234567891,2147483647,4294967291):
        for cap in (None,38):
            x=complete_split(n,cap)
            expected=next((i for i in range(2,isqrt(n)+1) if not n%i),None)
            assert (x is None)==(expected is None)
            if x:assert 1<x<n and n%x==0
    print('10 larger block tests verified, including capped and uncapped execution.')
def large(ps):
    rows=[]
    for f in sorted((root/'fixtures').glob('*.json')):
        case=json.loads(f.read_text())
        N=case['N'];n=N.bit_length()
        z=quick_split(N)
        # All known-factor diagnostics are performed after the product-only call.
        p,q=case['p'],case['q']
        assert p*q==N
        if z is not None: assert z in (p,q)
        v=(p-1)*(q-1)
        lo=isqrt(4*N-1)+1; hi=isqrt(9*N//2);twor=((hi-lo+1)//2)*2
        m=1
        for r in ps:
            m*=r
            if m.bit_length()>=(4*n+4)//5:break
        g=gcd(m,v)
        assert (g*g>m*twor)==(case['kind']=='planted')
        D=1
        for r in ps:
            while v%r==0:
                D*=r
                v//=r
        assert D* v==(p-1)*(q-1)
        rows.append(dict(case=case['id'],bits=n,quick_hit=int(z is not None),base_G_bits=g.bit_length(),
            minimum_G_bits=(isqrt(twor*m)+1).bit_length(),smooth_part_bits=D.bit_length(),
            threshold_bits=twor.bit_length(),smooth_part_exceeds_threshold=int(D>twor),smooth_part=D))
    assert len(rows)==24
    for kind in ('control','planted'):
        for n in (2048,4096,8192):
            vals=[r for r in rows if r['case'].startswith(kind) and r['bits']==n]
            print(kind,n,'quick hits:',sum(r['quick_hit'] for r in vals),'of',len(vals),
                  'max smooth bits:',max(r['smooth_part_bits'] for r in vals),
                  '2R bits:',min(r['threshold_bits'] for r in vals),max(r['threshold_bits'] for r in vals))
    with (root/'results.csv').open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        out.writeheader();out.writerows(rows)
def coverage(ps):
    # Prove by upward rounding that product_(prime<=10^6)(1-prime^(-2/3))^-1 < 2^45.
    D=1<<50
    z=D
    for r in ps:
        lo,hi=0,D
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**3*r*r>=D**3:hi=mid
            else:lo=mid
        assert hi**3*r*r>=D**3 and hi<D
        z=(z*D+(D-hi)-1)//(D-hi)
    assert z<D*2**45
    print('Upper bound for Euler product:',z,'/',D,'< 2^45')
    from fractions import Fraction as Q
    for h,k in ((1024,120),(2048,273),(4096,578)):
        e=7*h//10
        b=Q(3400*h*h,1<<((h-e)//2))+Q(100*h*h,1<<(e//3-90))
        assert b< Q(1,1<<k)
        print('Product bits',2*h,'upper bound below 2^(-%d)'%k)
if __name__=='__main__':
    assert __debug__
    spf=sieve(1000000)
    ps=[i for i in range(2,len(spf)) if spf[i]==i]
    assert len(ps)==78498
    coverage(ps)
    poly()
    small(ps,spf)
    large(ps)
