"""Exact rational CRT squarehood-count enclosure; see fourier-discrepancy.md."""
from bisect import bisect_left
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
import random

N = 1790707753365795418841729699379193276395981524363782327873718589639655966058578374254964039644910359346857311359948708984278578450069871685344678652553655035251602806563637363071753327728754995053415389279785107516999221971781597724733184279534477239566789173532366357270583106789

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def certificate(n, primes):
    assert primes and len(set(primes)) == len(primes)
    M = C = 1
    B = F(1)
    for p in primes:
        assert p > 2 and prime(p) and gcd(p, n) == 1
        z = 2 if pow(n % p, (p-1)//2, p) == 1 else 0
        c = (p-1+z)//2
        b = min(F(1), F(isqrt(p)+1+z//2, c))
        M *= p
        C *= c
        B *= b+(1-b)/p
    return M, C, min(F(1), M.bit_length()*B)

def bounds(a, l, u):
    assert l <= u
    M, C, D = a
    k, r = divmod(u-l+1, M)
    v, e = F(C*r, M), C*D
    return (k*C+max(0, C-(M-r), ceil(v-e)),
            k*C+min(r, C, floor(v+e)))

def audit():
    rng = random.Random(20261214183012)
    checks = entries = 0
    for ps in ([3,5,7], [43,47,53,59], [101,103,107], [127,131,137]):
        a = certificate(N, ps)
        M, C, _ = a
        local = [{(t+N*pow(t,-1,p))*pow(2,-1,p)%p
                  for t in range(1,p)} for p in ps]
        weights = [M//p*pow(M//p,-1,p) for p in ps]
        xs = sorted(sum(t*w for t,w in zip(ts,weights))%M
                    for ts in product(*local))
        assert len(xs) == len(set(xs)) == C
        entries += C
        def prefix(t):
            q,r = divmod(t,M)
            return q*C+bisect_left(xs,r)
        for _ in range(250):
            l = rng.randrange(-M,2*M)
            u = l+rng.randrange(0,3*M)
            exact = prefix(u+1)-prefix(l)
            lo,hi = bounds(a,l,u)
            assert lo <= exact <= hi
            checks += 1
    print('CRT entries:', entries, 'interval checks:', checks)

def main():
    source = Path(__file__).resolve().parents[2]/'challenges.txt'
    if source.exists():
        line = next(s for s in source.read_text().splitlines() if s.startswith('RSA-280:'))
        assert int(line.split(':',1)[1]) == N
    l = isqrt(N)+1
    pmax = min((1<<464)-1, N//(1<<463))
    u = (pmax+N//pmax)//2
    mid = (l+u)//2
    primes = [p for p in range(3,2000,2) if prime(p)]
    print('Conditional 464-bit factor domain:', l,u,'width:',u-l+1)
    for k in (68,79,91,102,118,139):
        a = certificate(N,primes[:k])
        M,C,D = a
        print('primes:',k,'bits:',M.bit_length(),'D:',D)
        for lo,hi in ((l,u),(l,mid),(mid+1,u)):
            print('bounds:',*bounds(a,lo,hi))
        print('all circular intervals of length >=',floor(M*D)+1,
              'have survivors if this length fits the period')
    audit()

if __name__ == '__main__':
    main()
