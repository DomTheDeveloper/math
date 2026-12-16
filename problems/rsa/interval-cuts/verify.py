"""Read-only validation. Python 3.10+ standard library. Run with assertions enabled."""
from math import comb,isqrt,prod
from hashlib import sha256
from collections import Counter,defaultdict
from pathlib import Path
from statistics import median
import csv,subprocess,sys
from cover import count
from simulation import Map
from local.verify_local import certified
P=Path(__file__).resolve().parent
if not __debug__:raise ValueError('Assertions are required')
def read(name):
    with (P/name).open(newline='') as f:return list(csv.DictReader(f))
def small():
    def prime(n):return n>1 and all(n%k for k in range(2,isqrt(n)+1))
    answers={}
    for n in range(15,32768,2):
        q=next((k for k in range(3,isqrt(n)+1,2) if n%k==0),None)
        if q and q*q<n and prime(n//q):answers[n]=q
    rows=read('results/Small.csv')
    assert len(rows)==6169==len(answers) and set(answers)=={int(x['N']) for x in rows}
    direct=0
    for x in rows:
        n,p,q=[int(x[k]) for k in ('N','p','q')]
        assert q==answers[n] and p*q==n
        m=1;k=0
        while True:
            k+=1;f=(-1)**m*comb(n-1,m)%n
            if f!=1:break
            assert m<q
            m=min(2*m,isqrt(n))
        assert q<=m<2*q and (1-f)%n==p and k==int(x['coeff_calls'])
        root=isqrt(n)
        v=(-1)**root*comb(n-1,root)%n
        assert (v==1)==int(x['one_is_one']) and ((1-v)%n==p)==int(x['one_decodes_p'])
        if n<4096:
            a=isqrt(4*n)+1;a+=(n+1-a)%4
            b=n//3+3;b-=(b-n-1)%4
            for t in range(a-1,b+2):
                m=isqrt(n) if t*t<4*n else (t-1-isqrt(t*t-4*n))//2
                assert (q<=m)==(p+q>t)
                direct+=1
    assert direct==476206 and sum(int(x['one_decodes_p']) for x in rows)==2149
    print('6,169 exhaustive products, 476,206 integer thresholds and coefficient schedules passed.')
def timing():
    inputs=read('products.csv')
    clocks=read('results/Costs.csv');cuts=read('results/Cuts.csv')
    assert len(inputs)==48 and len(clocks)==240 and len(cuts)==6300
    assert len(set((r['id'],r['mode']) for r in clocks))==240
    by=defaultdict(list);peaks=defaultdict(list)
    for row in cuts:by[row['id'],row['mode']].append(row)
    for r in clocks:
        i=r['id'];mode=r['mode'];n=int(inputs[int(i)-1]['N'])
        q,s=int(r['q']),int(r['S'])
        assert n.bit_length()==int(r['bits']) and 1<q and q*q<n and n%q==0 and s==q+n//q
        seq=by[i,mode]
        if mode=='fused':assert not seq;continue
        assert len(seq)==int(r['decisions']) and sum(int(l['ns']) for l in seq)<=int(r['total_ns'])
        if n.bit_length()==64:peaks[mode].append(int(max(seq,key=lambda z:int(z['ns']))['cut']))
        L=0;H=(isqrt(n)-1)//2;a=isqrt(4*n)+1;a+=(n+1-a)%4
        b=n//3+3;b-=(b-n-1)%4
        for j,v in enumerate(seq,1):
            assert L==int(v['lo']) and H==int(v['stop']) and j==int(v['cut'])
            m,u,w=[int(v[k]) for k in ('prefix','threshold','hit')]
            assert (q<=2*m+1)==w
            if mode.startswith('sum'):
                assert u==a+4*((b-a)//8) and (s>u)==w
                if w:a=u+4
                else:b=u
            else:assert m==(L+H)//2 and u==0
            if w:H=m
            else:L=m
        if mode.startswith('sum'):assert s==a==b
        else:assert L+1==H and 3+2*L==q
    assert min(peaks['sum'])==29 and max(peaks['sum'])==31 and set(peaks['factor'])=={1}
    for mode in ('sum','factor','sum_index','factor_index','fused'):
        print(mode, 'median ms at 64 bits',median(int(r['total_ns']) for r in clocks if r['bits']=='64' and r['mode']==mode)/1e6)
    print('All 6,300 logged decisions and 240 final products passed.')
def hybrid():
    a=read('results/Hybrid_small.csv');b=read('results/Hybrid.csv')
    assert (len(a),len(b))==(6169,48)
    for r in a+b:
        n,q,L,U=map(int,[r[k] for k in ('N','q','L','U')])
        assert L<=q<=U<=isqrt(n) and n%q==0 and q+n//q==int(r['S'])
        if r['combination']:
            _,hits=certified(n,L,U,3,'odd_factorial',list(map(int,r['combination'].split())))
            assert hits==[q]
        else:assert q==L==U
    assert sum(bool(r['combination']) for r in a)==3633
    print('All 6,217 combined-method products and their terminal certificates passed.')
def covering():
    # Elementary rational bounds for the constant. Bound e^(3/2) by the sum through degree 5 plus its tail.
    from fractions import Fraction as F
    from math import factorial
    u=F(3,2);upper=sum(u**i/factorial(i) for i in range(6))+u**6/factorial(6)/(1-u/7)
    assert upper<F(449,100) and F(1013,1000)**512>513 and F(1414,1000)**2<2
    assert F(1414,1000)/F(449,100)/F(1013,1000)>F(31,100)
    for r in read('results/Cover.csv'):
        n,t,z=[int(r[k]) for k in ['n','t','cells']]
        assert count(n,t)==z and (z-1).bit_length()==int(r['threshold_bits'])
        if n==2048:assert (z+2**500-1)//2**500==int(r['after_500'])
    trials=read('results/Simulated.csv')
    inputs=read('data/controls.csv');known=read('data/control_scoring.csv')
    assert len(inputs)==len(known)==82 and len(trials)==246
    for t,bound in [(512,905),(4096,62),(262144,1)]:
        M=Map(2048,t)
        observed=[]
        for r,k,w in zip(inputs,known,[s for s in trials if int(s['t'])==t],strict=True):
            n=int(r['N']);q,p=sorted((int(k['q']),int(k['p'])))
            assert sha256(str(n).encode()).hexdigest()==r['digest']==k['digest']
            assert p*q==n and n.bit_length()==2048 and r['id']==k['id']==w['id']
            lo,hi=0,M.count;bits=''
            for _ in range(500):
                if hi-lo==1:break
                z=(lo+hi)//2;cut=M.at(z-1)[1]
                if q<=cut:hi=z;bits+='1'
                else:lo=z;bits+='0'
            assert sha256(bits.encode()).hexdigest()==w['answers_sha256']
            assert hi-lo==int(w['remaining'])<=bound
            assert M.at(lo)[0]<=q<=M.at(hi-1)[1]
            observed.append(hi-lo)
        print('Degree',t,'82 simulated paths, min/max remaining',min(observed),max(observed))
if __name__=='__main__':
    small();timing();hybrid()
    subprocess.run([sys.executable,'-IB',str(P/'local/verify_local.py')],check=True)
    covering()
    print('All checks passed.')
