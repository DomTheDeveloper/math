"""Independent prime proof and timing table audit. Python 3.12, standard library."""
from pathlib import Path
from functools import lru_cache
from math import gcd, prod, isqrt
from statistics import median
import csv,io,json,sys
from measure import HERE, PHASES, sequence

@lru_cache(None)
def prime(p):
    if p<=2**18:
        return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
    a,f=proofs[str(p)]
    assert 1<a<p and all(1<int(q)<p and type(e)==int and e>0 for q,e in f.items())
    return (prod(int(q)**e for q,e in f.items())==p-1 and pow(a,p-1,p)==1
            and all(prime(int(q)) and gcd(pow(a,(p-1)//int(q),p)-1,p)==1 for q in f))

def table(records):
    assert len(records)==20
    pairs={}
    times={}
    for row,(case,n,engine) in zip(records,sequence(),strict=True):
        assert (row['case'],row['engine'])==(case,engine)
        assert row['exit_status']==0 and row['result']==('squares' if engine=='archive' else 'split')
        ns=row['elapsed_ns']
        assert type(ns)==int and ns>0
        p,q=int(row['p']),int(row['q'])
        assert 1<p<q and p*q==n and prime(p) and prime(q)
        assert p.bit_length()==q.bit_length() and (p+q)**2-4*n==(q-p)**2
        assert pairs.setdefault(case,(p,q))==(p,q)
        if engine=='cado':
            ev=row['evidence']
            assert all(any(line.startswith('Info:'+s+':') for line in ev) for s in PHASES)
            assert any(line.startswith('params.c') for line in ev)
            assert any('entire Complete Factorization' in line for line in ev)
        times.setdefault(case,{})[engine]=ns
    f=io.StringIO()
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['case','digits','bits','archive_s','cado_s','msiqs_s','cado_over_archive','cado_over_msiqs','p','q'])
    for case,t in times.items():
        p,q=pairs[case]
        n=p*q
        w.writerow([case,len(str(n)),n.bit_length()]+
                   [f'{t[e]/1e9:.9f}' if e in t else '' for e in ('archive','cado','msiqs')]+
                   [f'{t["cado"]/t[e]:.6f}' if e in t else '' for e in ('archive','msiqs')]+[p,q])
    primary=[t for t in times.values() if 'archive' in t]
    assert len(primary)==6
    for engine in ('archive','msiqs'):
        ratios=[t['cado']/t[engine] for t in primary]
        c=sum(t['cado'] for t in primary)/1e9
        s=sum(t[engine] for t in primary)/1e9
        print(engine, 'wins',sum(r>1 for r in ratios),'of',len(ratios),
              'total_s',s,'cado_s',c,'aggregate_ratio',round(c/s,6),
              'paired_median',round(median(ratios),6))
    print('Verified all 20 splits on 7 products, 14 prime proofs and all CADO stage records.')
    return f.getvalue().encode('ascii')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable Python assertions')
    proofs=json.loads((HERE/'primes.json').read_text())
    if len(sys.argv)==2:
        d=Path(sys.argv[1])
        records=[json.loads((d/f'{case}-{engine}.json').read_text()) for case,_,engine in sequence()]
        result=table(records)
        (d/'measurements.json').write_text(json.dumps(records,indent=2)+'\n')
        (d/'timings.csv').write_bytes(result)
    else:
        result=table(json.loads((HERE/'measurements.json').read_text()))
        assert result==(HERE/'timings.csv').read_bytes()
