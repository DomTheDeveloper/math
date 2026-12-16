"""Regenerate the 48 inputs from the preceding small timed panel. Requires gmpy2."""
from random import Random
from pathlib import Path
import csv
def samples(widths=(28,36,44,52,60,64),count=8):
    from gmpy2 import is_prime
    for width in widths:
        rng=Random(20261216+width);used=set();h=width//2
        def prime():
            while True:
                x=(1<<(h-1))|rng.getrandbits(h-1)|1
                if is_prime(x):return x
        while len(used)<count:
            p,q=sorted([prime(),prime()],reverse=True)
            n=p*q
            if p==q or n.bit_length()!=width or n in used:continue
            used.add(n);yield width,n,p,q

if __name__=='__main__':
    src=list(csv.DictReader((Path(__file__).parent/'products.csv').open()))
    assert [(w,n) for w,n,p,q in samples()]==[(int(r['bits']),int(r['N'])) for r in src]
    print('All synthetic timing inputs matched.')
