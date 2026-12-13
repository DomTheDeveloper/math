"""Audit the one-screening-gcd rule. Supply the extracted PQ_Solver directory."""
from itertools import product
from math import gcd
from pathlib import Path
import csv, json, sys

def screen(n, residues):
    """Test any finite stream. Zero residues cannot separate factors."""
    acc = 1
    for x in residues:
        x %= n
        if x:
            nxt = acc * x % n
            if nxt == 0:
                break
            acc = nxt
    return gcd(acc,n)

def audit(root):
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    sys.path.insert(0,str(root/'src'))
    from steps import events,lucas
    cap=547
    hits=wrap=rows=dense_count=dense_hits=0
    with (root/'data'/'legacy.csv').open() as handle:
        for row in csv.DictReader(handle):
            n=int(row['N'])
            ds=[]
            has_hit=False
            for idx,chain in enumerate(events(cap)):
                last=1
                absorbing=False
                v=2 if idx==0 else 2*pow(7,-1,n)%n
                for _,e in chain:
                    v=pow(v,e,n) if idx==0 else lucas(v,e,n)
                    x=(v-idx-1)%n
                    dense_count+=1
                    g=gcd(x,n)
                    has_hit |= 1<g<n
                    if not x:
                        absorbing=True
                    else:
                        assert not absorbing
                        last=x
                ds.append(last)
            d=screen(n,ds)
            assert 0<d<n and n%d==0
            assert (d>1)==has_hit==bool(int(row['dense_either']))
            rows+=1
            hits+=d>1
            dense_hits+=has_hit
            wrap+=(ds[0]*ds[1])%n==0
    triples=0
    for n in range(2,65):
        for rhs in product(range(n),repeat=3):
            d=screen(n,rhs)
            assert 1<=d<n and n%d==0
            assert (d>1)==any(1<gcd(r,n)<n for r in rhs)
            triples+=1
    return dict(products=rows,cap=cap,dense_gcds=dense_count,dense_hits=dense_hits,
                old_retention_gcds=rows+wrap,zero_products=wrap,
                one_screen_gcds=rows,one_screen_hits=hits,exhaustive_triples=triples)

if __name__=='__main__':
    print(json.dumps(audit(Path(sys.argv[1]).resolve()),indent=2))
