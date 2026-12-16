"""Build recursive Lucas certificates for the four already known benchmark primes."""
import json,csv,math
from flint import fmpz
from pathlib import Path
here=Path(__file__).resolve().parent
proof={}
def certify(n):
    if n==2 or str(n) in proof:return
    fs=sorted([(int(q),int(e)) for q,e in fmpz(n-1).factor()])
    assert math.prod(q**e for q,e in fs)==n-1
    for q,e in fs:certify(q)
    for a in range(2,n):
        if pow(a,n-1,n)==1 and all(math.gcd(pow(a,(n-1)//q,n)-1,n)==1 for q,e in fs):
            proof[str(n)]={'a':a,'factors':[[str(q),e] for q,e in fs]}
            return
    raise ValueError(n)
for r in csv.DictReader((here/'results/Witnesses.csv').open()):
    certify(int(r['p']));certify(int(r['q']))
(here/'results/Primality.json').write_text(json.dumps(proof,indent=2,sort_keys=True)+'\n')
print('Recursive prime certificates',len(proof))
