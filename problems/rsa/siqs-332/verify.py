"""Check the archived congruences, prime certificates and arithmetic using Python 3.9+."""
from math import gcd, isqrt, prod
from pathlib import Path
import csv, json, hashlib

HERE = Path(__file__).resolve().parent

def check(ok, reason):
    if not ok:
        raise ValueError(reason)

def tables(name):
    with (HERE / 'results' / name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

def verify_primes(proof):
    # Lucas criterion. Full factorizations of n-1 are checked in increasing order.
    proven = {2}
    for n in sorted(map(int, proof)):
        record = proof[str(n)]
        a = int(record['a'])
        terms = [(int(q), int(e)) for q,e in record['factors']]
        check(n > 2 and 1 < a < n, 'invalid base')
        check(all(q in proven and 1 <= e <= n.bit_length() for q,e in terms), 'unproved subfactor')
        check(prod(q**e for q,e in terms) == n-1, 'wrong factorization of n-1')
        check(pow(a,n-1,n) == 1, 'Fermat test failed')
        for q,_ in terms:
            check(gcd(pow(a,(n-1)//q,n)-1,n) == 1, 'order test failed')
        proven.add(n)
    return proven

def main():
    primes = verify_primes(json.loads((HERE/'results/Primality.json').read_text()))
    runs = {r['run']:r for r in tables('Benchmarks.csv')}
    certified = {r for r in runs if runs[r]['status']=='certified'}
    check(certified == {'330','retry332','trial332m2'}, 'missing run')
    inputs = list(csv.DictReader((HERE/'data'/'inputs.csv').open()))
    check({r['bits'] for r in inputs}=={'330','332','340'}, 'unexpected sizes')
    for r in inputs:
        h = hashlib.sha256(r['N'].encode()).hexdigest()
        check(h == r['sha256'] and int(r['N']).bit_length()==int(r['bits']), 'input hash or size')
        check(all(h == v['input_hash'] for v in runs.values() if v['bits']==r['bits']), 'input differs from run')
    seen = set()
    for row in tables('Witnesses.csv'):
        tag = row['run']
        check(tag in certified and tag not in seen, 'unexpected witness')
        seen.add(tag)
        r = runs[tag]
        n,x,y,s,d,p,q,S = (int(row[k]) for k in ('N','x','y','sign','gcd','p','q','S'))
        check(n.bit_length()==int(r['bits'])==int(row['bits']), 'size mismatch')
        check(hashlib.sha256(str(n).encode()).hexdigest()==r['input_hash'], 'input mismatch')
        check(s in (-1,1) and (x*x-y*y)%n==0, 'not a square congruence')
        check(gcd(x+s*y,n)==d and 1<d<n, 'improper gcd')
        check(p>q and p in primes and q in primes, 'prime certificate failed')
        check(p*q==n and p+q==S and d in (p,q), 'product or sum mismatch')
        delta = isqrt(S*S-4*n)
        check((S+delta,S-delta)==(2*p,2*q), 'quadratic recovery failed')
        meta = json.loads((HERE/'traces'/(tag+'.json')).read_text())
        check(meta['status']==0 and meta['digest']==r['input_hash'], 'trace metadata mismatch')
        check(str(meta['elapsed'])==row['seconds']==r['elapsed_s'], 'inconsistent timing fields')
        check(f'{n}: {q} {p}' in (HERE/'traces'/(tag+'.out')).read_text(), 'factor output mismatch')
        print(f"{tag} passed ({n.bit_length()} bits, recorded {row['seconds']} s)")
    check(seen==certified and runs['340']['status']=='interrupted', 'status mismatch')
    check(runs['retry332']['input_hash']==runs['trial332m2']['input_hash'], 'repeat input mismatch')
    progress, cycles = tables('Progress.csv'), tables('Cycles.csv')
    check(len(progress)==len(cycles)==7113, 'incomplete checkpoint data')
    last_time, last_count, last_edges = 0, 0, 0
    gate = 1
    for t,c in zip(progress,cycles):
        us, count, raw = int(t['us']), int(t['cycles']), int(c['raw'])
        check(t['polynomials']==c['polynomials'] and t['cycles']==c['all_cycles'], 'checkpoint mismatch')
        check(int(t['matrix_target'])==75775 and int(c['restricted_cycles'])+int(c['extra_cycles'])==count, 'cutoff mismatch')
        check(us>=last_time and count>=last_count and raw>=last_edges, 'out of order')
        if gate<=4 and 4*count>=75775*gate:
            print(f'First checkpoint at {25*gate}% of target: {us/1e6:.3f} s, {raw:,} raw, {count:,} combinations')
            gate+=1
        last_time, last_count, last_edges = us, count, raw
    check(gate==5 and (last_edges,last_count)==(1494108,76129), 'incomplete collection')
    print(f'{len(primes)-1} Lucas certificates verified. The only seed prime is 2.')
    print('Timing entries agree across the supplied files. Elapsed time is an observation.')
if __name__=='__main__':
    main()
