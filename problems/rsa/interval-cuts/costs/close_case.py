"""A deliberately constructed arithmetic example. No key material. Verification uses Python integers."""
from pathlib import Path
import json,csv
from math import isqrt, gcd
from statistics import median
from time import perf_counter_ns
P=Path(__file__).parent
W=1<<512
def witness(l):
    for a in range(2,256):
        if pow(a,(l-1)//2,l)==l-1:return a
    return 0
def generate():
    from gmpy2 import is_prime
    base=3*(1<<510)
    for j in range(2_000_000):
        q=(base+3*j)*W+1;p=q+W
        if not is_prime(q) or not is_prime(p):continue
        a=witness(p);b=witness(q)
        if a and b:return dict(j=j,N=str(p*q),p=str(p),q=str(q),base_p=a,base_q=b)
    raise RuntimeError('No example in generator range')
def first_square(n):
    # Just the first square above the product. No iteration after a miss.
    a=1+isqrt(n-1)
    d=a*a-n
    b=isqrt(d)
    if b*b!=d:return None
    return a+b,a-b
def verify(r):
    n,p,q=map(int,(r['N'],r['p'],r['q']))
    assert n==p*q and p-q==W and n.bit_length()==2048 and first_square(n)==(p,q)
    for u,a in [(p,r['base_p']),(q,r['base_q'])]:
        assert u.bit_length()==1024 and (u-1)%W==0 and W*W>u
        assert pow(a,(u-1)//2,u)==u-1 and gcd(2,u)==1
    # For each prime r | u, ord_r(a) | u-1 yet ord_r(a) does not divide (u-1)/2.
    # Thus W | ord_r(a) | r-1 and every prime divisor exceeds sqrt(u).
    controls=list(csv.DictReader((P.parent/'data/controls.csv').open()))
    assert len(controls)==82 and all(first_square(int(x['N'])) is None for x in controls)
def main():
    path=P/'Close_case.json'
    if not path.exists():
        start=perf_counter_ns();r=generate();r['construction_ns']=perf_counter_ns()-start
        path.write_text(json.dumps(r,indent=2)+'\n')
    r=json.loads(path.read_text());verify(r)
    print('j, generation s, witnesses',r['j'],r['construction_ns']/1e9,r['base_p'],r['base_q'])
    n=int(r['N']);pq=int(r['p']),int(r['q'])
    z=[]
    for i in range(101):
        a=perf_counter_ns();check=first_square(n);dt=perf_counter_ns()-a
        assert check==pq;z.append(dt)
    print('median extraction microseconds',median(z)/1000,'first-square checks on the separate 82 controls: 0 successes')
    (P/'Close_times.csv').write_text('repetition,ns\n'+''.join(f'{i+1},{x}\n' for i,x in enumerate(z)))
if __name__=='__main__':main()
