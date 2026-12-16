"""Exhaustive control set, plus binomial-prefix checks. No external data."""
from cuts import *
from math import comb
from collections import Counter
from pathlib import Path
import csv
def dataset(M=32768):
    P=[]
    for x in range(3,M//3+1,2):
        if all(x%j for j in range(3,isqrt(x)+1,2)):P.append(x)
    for j,q in enumerate(P):
        if q*q>=M:break
        for p in P[j+1:]:
            if p*q>=M:break
            yield p*q,p,q
def coeff(n,m):
    return (-1)**m*comb(n-1,m)%n
def double(n):
    a=1;c=0
    while True:
        v=coeff(n,a);c+=1
        if v!=1:
            p=(1-v)%n
            assert p*p>n and p<n and n%p==0
            return p,c
        if a>=isqrt(n):raise RuntimeError
        a=min(isqrt(n),2*a)
def main():
    counts=Counter();rows=[]
    for n,p,q in sorted(dataset()):
        s=p+q;data=dict(N=n,p=p,q=q)
        for mode in ['sum','factor','sum_index','factor_index','fused']:
            u,v,steps,units,_,trace=fused(n) if mode=='fused' else solve(n,mode,True)
            assert u==q and v==s
            for j,L,U,m,t,a,*_ in trace:
                assert L<=(q-3)//2<U and int((q-3)//2<m)==a
                if t:assert (s>t)==bool(a)
            data[mode]=steps;counts[mode]+=steps
        # Every integer threshold (including both boundary equalities) on the smallest panel.
        if n<4096:
            x,y,D=public(n)
            for t in range(x-1,y+2):
                assert (below(n,t)>(q-3)//2)==(s>t)
                counts['all_thresholds']+=1
        v,c=double(n);assert v==p;data['coeff_calls']=c
        end=coeff(n,isqrt(n))
        data['one_decodes_p']=int((1-end)%n==p)
        data['one_is_one']=int(end==1)
        if p<4*q:
            assert (1-end)%n==p
            counts['ratio4']+=1
        assert coeff(n,q-1)==1 and (1-coeff(n,q))%n==p
        rows.append(data)
    assert coeff(115,10)==1
    print('count',len(rows),'64 bit steps not included',counts)
    print('coefficient max calls',max(u['coeff_calls'] for u in rows),'one decodes p',sum(u['one_decodes_p'] for u in rows),'one is one',sum(u['one_is_one'] for u in rows))
    target=Path(__file__).parent/'results/Small.csv'
    with target.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
