"""Oracle-aided coverage only. The simulator uses the known scoring q to answer cuts."""
from math import isqrt
from bisect import bisect_right
from hashlib import sha256
from statistics import median
from pathlib import Path
import csv
from cover import bands
P=Path(__file__).parent
class Map:
    def __init__(self,n,t):
        self.offset=[0];self.B=[]
        for L,U,d,w,h in bands(n,t):
            self.B.append((L,U,d,w));self.offset.append(self.offset[-1]+h)
        self.count=self.offset[-1]
    def at(self,i):
        j=bisect_right(self.offset,i)-1
        L,U,d,w=self.B[j]
        x=L+(i-self.offset[j])*w
        return x,min(U,x+w-1),d
def main():
    out=[]
    inputs=list(csv.DictReader((P/'data/controls.csv').open()))
    known=list(csv.DictReader((P/'data/control_scoring.csv').open()))
    for t in [512,4096,262144]:
        M=Map(2048,t)
        for r,ref in zip(inputs,known,strict=True):
            n=int(r['N'])
            assert n.bit_length()==2048 and sha256(r['N'].encode()).hexdigest()==r['digest']==ref['digest']
            q,p=sorted((int(ref['p']),int(ref['q'])))
            assert p*q==n and p>q and q>2
            a,b=0,M.count;bits=[];trivial=0;after=None
            for j in range(500):
                if b==a+1:break
                z=(a+b)//2
                _,h,_=M.at(z-1)
                if h>isqrt(n):yes=True;trivial+=1
                else:yes=(p+q)*h>=n+h*h
                assert yes==(q<=h)
                bits.append('1' if yes else '0')
                if yes:b=z
                else:a=z
                assert M.at(a)[0]<=q<=M.at(b-1)[1]
            remaining=b-a
            assert remaining<=(M.count+(1<<500)-1)//(1<<500)
            # Check the simulated leaf lies in this consecutive list of terminal cells.
            hits=[i for i in range(a,b) if M.at(i)[0]<=q<=M.at(i)[1]]
            assert len(hits)==1
            l,h,d=M.at(hits[0])
            out.append(dict(id=r['id'],t=t,comparisons=len(bits),automatic=trivial,
                remaining=remaining,covered=1,d=d,cell_width_bits=(h-l+1).bit_length(),
                answers_sha256=sha256(''.join(bits).encode()).hexdigest()))
        z=[r for r in out if r['t']==t]
        print(t,'coverage',sum(r['covered'] for r in z),'remaining min median max',
              *[g(r['remaining'] for r in z) for g in [min,median,max]],'max comparisons',max(r['comparisons'] for r in z))
    with (P/'results/Simulated.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
if __name__=='__main__':main()
