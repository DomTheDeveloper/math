"""Finite checkpoint probabilities by counting in cyclic groups, no Monte Carlo.
Use ordered pairs of distinct primes in [X,2X), B=floor(sqrt(X)).
"""
from collections import defaultdict
from math import gcd, isqrt, prod
from itertools import permutations, product
import csv,sys

def primes(limit):
    flags=bytearray([1])*limit
    flags[:2]=b'\0\0'
    for j in range(2,isqrt(limit-1)+1):
        if flags[j]: flags[j*j::j]=bytes(1+(limit-1-j*j)//j)
    return [i for i,flag in enumerate(flags) if flag]

def law(p,base,factors,cap):
    # In a cyclic group of size m the CDF at t is gcd(m,lcm(1,...,t))/m.
    m=p-1
    if base==2:
        for l in factors:
            while m%l==0 and pow(2,m//l,p)==1:
                m//=l
    count=1
    jumps=[]
    for l in factors:
        h=l
        while h<=cap and m%h==0:
            jumps.append((h,l))
            h*=l
    if base==2:
        if prod(l for h,l in jumps)!=m: return {0:1.0}
        return {max((h for h,l in jumps),default=1):1.0}
    row={1:1/m}
    for h,l in sorted(jumps):
        row[h]=count*(l-1)/m
        count*=l
    row[0]=(m-count)/m  # 0 denotes a first hit strictly beyond cap
    assert abs(sum(row.values())-1)<1e-12
    return row

def probabilities(rows):
    # Subtract the diagonal to condition on distinct primes.
    total=defaultdict(float)
    same=defaultdict(float)
    n=len(rows)
    for row in rows:
        for t,z in row.items():
            total[t]+=z
            same[t]+=z*z
    ties={t:(total[t]**2-same[t])/(n*(n-1)) for t in total}
    end=2*(total[0]/n-ties.get(0,0))
    return end,1-sum(ties.values())

def table(X):
    P=primes(2*X)
    points=[p for p in P if p>=X]
    B=isqrt(X)
    rows=[[],[]]
    for p in points:
        m=p-1
        f=[]
        for l in P:
            if l*l>m:break
            if m%l==0:
                f.append(l)
                while m%l==0: m//=l
        if m>1:f.append(m)
        for j,base in enumerate((None,2)):
            rows[j].append(law(p,base,f,B))
    result=[probabilities(r) for r in rows]
    if X==16:
        for ix,base in enumerate((None,2)):
            a=b=count=0
            for p,q in permutations(points,2):
                pairs=product(range(1,p),range(1,q)) if not base else [(2,2)]
                sub1=sub2=cases=0
                for u,v in pairs:
                    e=1
                    hit=False
                    for t in range(1,B+1):
                        e=e*t//gcd(e,t)
                        apart=(pow(u,e,p)==1)!=(pow(v,e,q)==1)
                        hit |= apart
                    sub1+=apart
                    sub2+=hit
                    cases+=1
                a+=sub1/cases
                b+=sub2/cases
                count+=1
            assert max(abs(a/count-result[ix][0]),abs(b/count-result[ix][1]))<1e-11
    return [X,len(points),B]+[f'{x:.9f}' for pair in result for x in pair]

if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['X','primes','B','unit_endpoint','unit_retained','base2_endpoint','base2_retained'])
    for j in (4,8,12,16,18,20):
        out.writerow(table(1<<j))
