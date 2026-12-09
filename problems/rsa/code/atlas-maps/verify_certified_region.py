"""Deterministic regression tests for the region certificate contract."""
from math import isqrt
from random import Random
from time import perf_counter
from certified_region import region_oracle, _basis, _certificates

# Found by deterministic positive-control probe at main 4c7412b.
# All p,q are verified divisors; no inference from test generation is used by solver.
CASES = [
    (612928377526188198203429,1062007886161,577141079189,1062007717443,1062008602256,1),
    (50544440052626182929237040081,275738600686981,183305637755101,275738600252551,275738615246579,2),
    (1057353606337323335272073,1070488423799,987730070527,1070487453182,1070488467220,6),
]


def verify():
    t=perf_counter(); rng=Random(2026120710484102); checks=0
    for n,p,q,lo,hi,m in CASES:
        assert p*q==n and n%p==0 and n//p==q and p>isqrt(n) and lo<=p<=hi
        assert 65536<hi-lo and hi-lo+1<=isqrt(isqrt(n))
        status,d=region_oracle(n,lo,hi,m=m)
        assert status!='empty' and (status=='unknown' or lo<=d<=hi and n%d==0)
        checks+=1
    for _ in range(200):
        n=rng.randrange(4,30000);lo=rng.randrange(2,n);hi=rng.randrange(lo,min(n,lo+400))
        truth=[d for d in range(lo,hi+1) if n%d==0]
        status,d=region_oracle(n,lo,hi,m=1)
        assert (status,d)==(('found',truth[0]) if truth else ('empty',None))
        checks+=1
    # Width exceeds exhaustive cutoff. Exact independently checkable fixtures.
    for n,p,q,_,_,_ in CASES:
        for lo,hi in [(p-33000,p+33000),(p+100000,p+166000),(q-100000,q-34000)]:
            truth=[d for d in range(lo,hi+1) if n%d==0]
            status,d=region_oracle(n,lo,hi,m=3)
            assert (status,d)==(('found',truth[0]) if truth else ('empty',None))
            checks+=1
    # Strict norm and exact row membership are necessary, including rejection of forged constant row.
    B=_basis(77,10,2,1)
    assert not _certificates(B,[[1,0,0]],2,8,1)
    assert not _certificates(B,[B[0]],2,77,1)  # equality not sufficient
    assert region_oracle(77,0,4)==('unknown',None)
    checks+=3
    print(f'{checks} checks passed in {perf_counter()-t:.3f} s')

if __name__=='__main__':verify()
