"""One prespecified product per size. No arithmetic conditions besides primality, size and distinctness."""
from hashlib import shake_256,sha256
from gmpy2 import is_prime
import csv
SIZES=(330,332,340)
def prime(bits,draw,side):
    m=bits//2
    for j in range(100000):
        b=shake_256(f'paired-sieves research / {bits} / {draw} / {side} / {j}'.encode()).digest((m+7)//8)
        z=(int.from_bytes(b,'big')%(1<<m))|(1<<(m-1))|1
        if is_prime(z,50):return z
    raise ValueError
def pair(n):
    for i in range(10000):
        p,q=sorted([prime(n,i,k) for k in ('left','right')],reverse=True)
        if p!=q and (p*q).bit_length()==n:
            return (p*q,p,q,i)
if __name__=='__main__':
    from pathlib import Path
    path=Path(__file__).resolve().parent/'data'/'inputs.csv'
    with path.open() as f:
        recorded={int(r['bits']): r for r in csv.DictReader(f)}
    for n in SIZES:
        N,p,q,i=pair(n)
        if str(N)!=recorded[n]['N'] or sha256(str(N).encode()).hexdigest()!=recorded[n]['sha256']:
            raise ValueError('input generation mismatch')
        print(n, 'bits, matched draw', i)
