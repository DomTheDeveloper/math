"""Combine the Boolean oracle with a degree-six certified last interval; synthetic data only."""
from cuts import *
from local.interval_lattice import guarantee,proof
from local.verify_local import certified
from exhaustive import dataset
from pathlib import Path
import csv
from statistics import median
P=Path(__file__).parent
def finish(n):
    start=perf_counter_ns()
    _,_,D=public(n)
    index=Hierarchy(n,D)
    low=0;stop=D;steps=0;weights='';check_ns=0
    while stop-low>1:
        L=3+2*low;U=1+2*stop
        radius=stop-low-1
        if n>36 and guarantee(n,L,radius,3,'odd_factorial'):
            t=perf_counter_ns()
            status,q,norm,weights=proof(n,L,U,3,'odd_factorial')
            check_ns=perf_counter_ns()-t
            assert status=='hit'
            break
        m=(low+stop)//2
        if index.prefix(m):stop=m
        else:low=m
        steps+=1
    else:
        L=U=q=3+2*low
    assert L<=q<=U and 1<q and q*q<n and n%q==0
    elapsed=perf_counter_ns()-start
    if weights:
        assert certified(n,L,U,3,'odd_factorial',[int(k) for k in weights.split()])==(norm,[q])
    return dict(N=n,bits=n.bit_length(),q=q,S=q+n//q,cuts=steps,L=L,U=U,slots=stop-low,
                combination=weights,local_ns=check_ns,total_ns=elapsed)
def save(name,rows):
    with (P/'results'/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def main():
    small=[]
    for n,p,q in sorted(dataset()):
        r=finish(n);assert r['q']==q
        small.append(r)
    print('exhaustive',len(small),'certified endgames',sum(bool(x['combination']) for x in small),flush=True)
    save('Hybrid_small.csv',small)
    rows=[]
    for x in csv.DictReader((P/'products.csv').open()):
        r=finish(int(x['N']));rows.append(r)
        if len(rows)%8==0:
            print(r['bits'],*(median(x[k] for x in rows[-8:]) for k in ('cuts','slots','local_ns','total_ns')),flush=True)
    save('Hybrid.csv',rows)
if __name__=='__main__':main()
