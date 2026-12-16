"""Standard-library verification of the supplemental arithmetic, including cover widths."""
from pathlib import Path
from statistics import median
from math import factorial,prod,isqrt
from collections import defaultdict
from hashlib import sha256
import csv,json
from close_case import verify
from balance import read,remaining,best
P=Path(__file__).parent
if not __debug__:raise RuntimeError('Enable Python assertions.')
def check():
    r=json.loads((P/'Close_case.json').read_text());verify(r)
    assert median(int(x['ns']) for x in read('Close_times.csv'))==4456
    summary=read('Conditional_times.csv')
    nc=0
    for t in [2,4,6,8,10,12]:
        T=t*(t+1)//2;m=t+1
        # Reconstruct lower approximations by exact integer bisection.
        upper=2**(T*41)*prod(factorial(j) for j in range(1,m))**2
        a=0;b=(t+2)<<20
        while a+1<b:
            k=(a+b)//2
            if k**(2*T)*m**m<upper:a=k
            else:b=k
        pow2=[]
        for h in range(256):
            u=1<<(64*256+h)
            for _ in range(8):u=isqrt(u)
            pow2.append(u)
        z=29
        for j in range(5,1024):
            length=1<<(j-5)
            for k in range(32):
                top=max(2*(32*j+k)*m*d-2048*32*d*(d+1) for d in range(1,m))
                e,h=divmod((top*8)//(t*m),256)
                R=a*pow2[h]*2**max(e,0)//2**(84+max(-e,0))
                z+=(length+2*R)//(1+2*R)
        panel=read(f'Local_{t:02d}.csv')
        assert len(panel)==(82 if t<=8 else 16)
        for v in panel:
            assert int(v['max_questions'])==(z-1).bit_length() and int(v['path_length'])<=int(v['max_questions'])
            assert int(v['local_ns'])==sum(int(v[k]) for k in ('matrix_ns','reduction_ns','roots_check_ns'))
            nc+=1
        for v in summary:
            if int(v['dimension'])!=m:continue
            assert z==int(v['cells']) and int(v['questions'])==(z-1).bit_length()
            a=panel[-16:] if v['group']=='last16' else panel
            if len(a)==16:assert [u['id'] for u in a]==['C'+str(i) for i in range(67,83)]
            assert median(int(u['local_ns']) for u in a)/1e9==float(v['median_s'])
    assert nc==360
    for r in read('Model_examples.csv'):
        b=float(r['price_s'])
        f,k,w,m=min((*best(int(v['cells']),b,float(v['median_s'])),int(v['dimension'])) for v in summary if v['group']=='last16')
        assert (f,k,w,m)==(float(r['illustrative_total_s']),int(r['questions']),int(r['cells']),int(r['dimension']))
    C=int(read('../results/Cover.csv')[0]['cells'])
    assert (remaining(C,499),remaining(C,500),remaining(C,501))==(1810,905,453)
    assert all(best(C,x,1)[0]==500*x+905 for x in [452,500,905])
    by=defaultdict(list)
    for r in read('../results/Cuts.csv'):
        if r['mode']=='factor_index':by[int(r['id'])].append(int(r['ns']))
    for i,(r,v) in enumerate(zip(read('../results/Hybrid.csv'),read('Tail_costs.csv'),strict=True),1):
        assert sum(by[i][int(r['cuts']):])==int(v['saved_cut_ns'])<int(r['local_ns'])==int(v['local_ns'])
    print('Passed: easy example, six integer cover counts, 360 timed outcomes, 48 suffixes, all model rows.')
if __name__=='__main__':check()
