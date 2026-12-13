"""Rebuild the fixed, synthetic comparison set. Only setup uses SymPy."""
import csv, random, io
from sympy import isprime

def products():
    rng = random.Random(202612130719)
    def draw(h):
        while True:
            x = rng.getrandbits(h) | (1 << (h - 1)) | 1
            if isprime(x):
                return x
    for digits, count in [(60, 3), (65, 2), (70, 1), (86, 1)]:
        h = ((10**digits).bit_length())//2
        for j in range(1,count+1):
            while True:
                p,q=sorted((draw(h),draw(h)))
                if p!=q and len(str(p*q))==digits: break
            yield f'D{digits}-{j}',p,q

def render():
    f = io.StringIO()
    out = csv.writer(f, lineterminator='\n')
    out.writerow(['case','digits','bits','N'])
    for case,p,q in products():
        n = p*q
        out.writerow([case,len(str(n)),n.bit_length(),n])
    return f.getvalue().encode('ascii')

if __name__=='__main__':
    import sys
    sys.stdout.buffer.write(render())
