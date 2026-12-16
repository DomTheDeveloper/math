from cuts import *
from pathlib import Path
from statistics import median
import csv
P=Path(__file__).parent
def bench():
    inputs=list(csv.DictReader((P/'products.csv').open()))
    methods=['sum','factor','sum_index','factor_index','fused']
    with (P/'results/Costs.csv').open('w',newline='') as fo,(P/'results/Cuts.csv').open('w',newline='') as ft:
        w=csv.writer(fo);t=csv.writer(ft)
        w.writerow(['bits','id','mode','q','S','decisions','counts','total_ns'])
        t.writerow(['bits','id','mode','cut','lo','stop','prefix','threshold','hit','tested_slots','counts','ns'])
        for i,row in enumerate(inputs):
            n=int(row['N']);bits=n.bit_length();assert bits==int(row['bits'])
            ref=None;timings={}
            for key in methods[i%5:]+methods[:i%5]:
                q,s,level,units,ns,cost=fused(n) if key=='fused' else solve(n,key,True)
                if ref is None:ref=(q,s)
                assert (q,s)==ref and 1<q and q*q<n and n%q==0
                for cut in cost:
                    j,L,U,m,v,hit,*_=cut
                    assert L<=(q-3)//2<U and int((q-3)//2<m)==hit
                    if v:assert (s>v)==bool(hit)
                    t.writerow([bits,i+1,key]+list(cut))
                w.writerow([bits,i+1,key,q,s,level,units,ns])
                timings[key]=round(ns/1e6,3)
            fo.flush();ft.flush()
            print(i+1,bits,*[timings[k] for k in methods],flush=True)
if __name__=='__main__':bench()
