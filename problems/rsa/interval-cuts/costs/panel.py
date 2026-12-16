"""Cost of the final local proof on synthetic, known-answer windows. No global search.
Fixed 2048-bit panel, t=2...14. The correct interval is supplied by the fixture.
A precomputed comparison path uses the generator's reference. Only the local proof is timed."""
from pathlib import Path
import sys,csv,hashlib,statistics,math,json
from time import perf_counter_ns
from bisect import bisect_right
from functools import lru_cache
from flint import fmpz_mat,fmpz_poly
P=Path(__file__).parent
sys.path.insert(0,str(P.parent))
from cover import F
@lru_cache(None)
def constant(t):
    # Strict downward approximation to sqrt(2)*(t+1)^(-1/t)*(product j!)^(1/T).
    T=t*(t+1)//2;m=t+1
    rhs=(2**T)*(math.prod(math.factorial(j) for j in range(1,m))**2)*(1<<(20*2*T))
    lo=0;hi=(t+2)<<20
    while lo+1<hi:
        z=(lo+hi)//2
        if z**(2*T)*m**m<rhs:lo=z
        else:hi=z
    assert lo**(2*T)*m**m<rhs<=(lo+1)**(2*T)*m**m
    return lo
class SmallTable:
    def __init__(self,t):
        self.rows=[(3,31,1,1)];self.off=[0,29]
        n=2048;m=t+1;b=constant(t)
        for j in range(5,1024):
            length=1<<(j-5)
            for k in range(32):
                L=(32+k)*length;v=32*j+k
                d=max(1,min(t,v*m//(32*n)))
                a,h=divmod(256*(2*v*d*m-32*n*d*(d+1))//(32*t*m),256)
                R=(b*F[h]<<max(0,a))>>(84+max(0,-a))
                w=2*R+1
                self.rows.append((L,L+length-1,d,w));self.off.append(self.off[-1]+(length+w-1)//w)
        self.total=self.off[-1]
    def cell(self,i):
        j=bisect_right(self.off,i)-1;L,U,d,w=self.rows[j];x=L+(i-self.off[j])*w
        return x,min(U,x+w-1),d
def data():
    samples=list(csv.DictReader((P.parent/'data/controls.csv').open()))
    refs=list(csv.DictReader((P.parent/'data/control_scoring.csv').open()))
    for s,r in zip(samples,refs,strict=True):
        n=int(s['N']);q,p=sorted((int(r['p']),int(r['q'])))
        assert hashlib.sha256(s['N'].encode()).hexdigest()==s['digest']==r['digest'] and n==p*q and n.bit_length()==2048
        yield s['id'],n,q,p
def given_window(M,n,q):
    # This uses q explicitly to answer threshold questions. It is not an N-only algorithm.
    a=0;b=M.total;j=0
    while b>a+1:
        m=(a+b)//2
        if q<=M.cell(m-1)[1]:b=m
        else:a=m
        j+=1
    L,U,d=M.cell(a)
    assert 3<=L<=q<=U
    return L,min(U,math.isqrt(n)),d,j
def proof_check_fixture(n,q,p,L,U,t,d):
    # Generate an integer-norm certificate for the known fixture and check its offset roots.
    assert p*q==n and 3<=L<=q<=U<p and n.bit_length()==2048 and t<=16
    m=t+1;c=(L+U)//2;R=U-c
    tick=perf_counter_ns()
    D=2**t*math.factorial(t)
    powers=[R**k for k in range(m)]
    f=[1];rows=[]
    for j in range(m):
        scale=(D//(2**j*math.factorial(j)))*n**max(d-j,0)
        rows.append([scale*a*r for a,r in zip(f,powers)]+[0]*(t-j))
        w=c-(2*j+1)*n
        f=[w*a+b for a,b in zip(f+[0],[0]+f)]
    A=fmpz_mat(rows)
    ready=perf_counter_ns()
    B=A.lll(delta=.99,eta=.51,gram='exact')
    reduced=perf_counter_ns()
    vectors=[[int(x) for x in row] for row in B.tolist()]
    value,j=min((sum(x*x for x in v),j) for j,v in enumerate(vectors))
    assert 0<m*value<D**2*L**(2*d)
    v=vectors[j]
    assert all(x%r==0 for x,r in zip(v,powers))
    pol=fmpz_poly([x//r for x,r in zip(v,powers)])
    roots=[c+int(u) for u,_ in pol.roots() if L<=c+int(u)<=U]
    assert [x for x in roots if n%x==0]==[q]
    end=perf_counter_ns()
    return ready-tick,reduced-ready,end-reduced,end-tick
def run(Ts,ids,save):
    for t in Ts:
        M=SmallTable(t)
        rows=[]
        for idx,n,q,p in data():
            if ids is not None and idx not in ids:continue
            L,U,d,j=given_window(M,n,q)
            u,v,w,y=proof_check_fixture(n,q,p,L,U,t,d)
            rows.append(dict(id=idx,t=t,d=d,max_questions=(M.total-1).bit_length(),path_length=j,slots_bits=(U-L+1).bit_length(),matrix_ns=u,reduction_ns=v,roots_check_ns=w,local_ns=y))
        if save:
            with (P/f'Local_{t:02d}.csv').open('w',newline='') as f:
                wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
        print('t',t,len(rows),'max questions',(M.total-1).bit_length(),'ms',round(statistics.median(x['local_ns'] for x in rows)/1e6,4),flush=True)
if __name__=='__main__':run([2,4,6,8,10,12],{'C01'},False)
