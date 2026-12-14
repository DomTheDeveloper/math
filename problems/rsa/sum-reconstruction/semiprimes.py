"""Deterministic positive-integer factorization reference for a mathematical study.

quick_split(n) ends in polynomial time and can return None.
factor(n) adds a complete but superpolynomial search. No saved tables or packages.
"""
from math import gcd, isqrt


def prime_prefixes(bits):
    """First primorial reaching each of four lengths, computed afresh."""
    goals = sorted({(k*bits+99)//100 for k in (55,65,80,100)})
    ps, m, v = [], 1, 2
    while goals:
        if all(v % p for p in ps if p*p <= v):
            ps.append(v)
            m *= v
            if m.bit_length() >= goals[0]:
                yield m
                while goals and m.bit_length() >= goals[0]:
                    goals.pop(0)
        v += 1


def check_sum(n, total):
    if total < 4 or total >= n+1:
        return None
    disc = total*total - 4*n
    if disc < 0:
        return None
    d = isqrt(disc)
    p = (total-d)//2
    if d*d == disc and 1 < p < n and n % p == 0 and p+n//p == total:
        return p
    return None


def fractions_split(n, m, s, c):
    """Test every convergent. No original denominator or ratio cutoff."""
    u, v = (s-c) % m, m
    y = c+u
    a0,a1,b0,b1 = 0,1,1,0
    while v:
        k,r = divmod(u,v)
        u,v = v,r
        a0,a1 = a1,k*a1+a0
        b0,b1 = b1,k*b1+b0
        if m % b1 == 0:
            p = check_sum(n, y-a1*(m//b1))
            if p is not None:
                return p
    return None


def quick_split(n, *, parity=True):
    """Return a proper divisor or None. An unresolved input may still be composite."""
    if n < 4:
        return None
    if n % 2 == 0:
        return 2
    root = isqrt(n)
    if root*root == n:
        return root
    lo = isqrt(4*n-1)+1
    if parity:
        # Each odd factor is a unit modulo 4 and (p-1)(q-1) is a multiple of 4.
        p = check_sum(n, lo+(n+1-lo)%4)
        if p is not None:
            return p
    hi = isqrt((9*n)//2)
    mid = (lo+hi)//2
    for m in prime_prefixes(n.bit_length()):
        for s in (n+1, -n-1):
            for c in (mid, lo):
                p = fractions_split(n,m,s,c)
                if p is not None:
                    return p
    return None


# Coefficients are in ascending order in the ring of integers modulo n.
def multiply(a,b,n):
    if not a or not b:
        return []
    if min(len(a),len(b)) <= 10:
        z = [0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                z[i+j] += x*y
        return [v%n for v in z]
    # Exact Kronecker substitution. A convolution coefficient cannot carry
    # into its neighbour with this many bytes per slot.
    w = (2*n.bit_length()+min(len(a),len(b)).bit_length()+7)//8
    def pack(arr):
        return int.from_bytes(b''.join(x.to_bytes(w,'little') for x in arr),'little')
    length = w*(len(a)+len(b)-1)
    raw = (pack(a)*pack(b)).to_bytes(length,'little')
    return [int.from_bytes(raw[i:i+w],'little')%n for i in range(0,length,w)]


def remainder(f,g,n):
    """Divide by a monic polynomial. Never invert a residue modulo n."""
    assert g[-1] == 1
    if len(f)<len(g):
        return f
    if len(g)<=12:
        r = f[:]
        for i in range(len(f)-len(g),-1,-1):
            c = r[i+len(g)-1]
            for j in range(len(g)-1):
                r[i+j]=(r[i+j]-c*g[j])%n
        return r[:len(g)-1]
    # Reverse the monic divisor and invert the resulting power series.
    k=len(f)-len(g)+1
    rev=g[::-1]
    inv=[1]
    while len(inv)<k:
        t=min(k,2*len(inv))
        tmp=multiply(rev[:t],inv,n)[:t]
        tmp=[(-v)%n for v in tmp]
        tmp[0]=(tmp[0]+2)%n
        inv=multiply(inv,tmp,n)[:t]
    q=multiply(f[::-1][:k],inv,n)[:k][::-1]
    sub=multiply(q,g,n)
    return [(f[i]-sub[i])%n for i in range(len(g)-1)]


def levels(leaves,n):
    yield leaves
    while len(leaves)>1:
        leaves=[multiply(leaves[i],leaves[i+1],n) if i+1<len(leaves) else leaves[i]
                for i in range(0,len(leaves),2)]
        yield leaves


def values(f,points,n):
    tree=list(levels([[(-v)%n,1] for v in points],n))
    rem=[remainder(f,tree[-1][0],n)]
    for layer in reversed(tree[:-1]):
        rem=[remainder(rem[i//2],g,n) for i,g in enumerate(layer)]
    return [r[0] for r in rem]


def complete_split(n, max_block=None):
    """Strassen-style search over 2..floor(sqrt(n)). None certifies prime (n>=2).

    With max_block=None, theoretical block length is about n**(1/4).
    A smaller positive cap lowers memory by increasing the number of batches.
    """
    if n<2:
        raise ValueError('Expected n >= 2')
    limit=isqrt(n)
    if limit < 2:
        return None
    d=isqrt(limit-2)+1
    if max_block is not None:
        if max_block<1:
            raise ValueError('The block cap must be positive')
        d=min(d,max_block)
    f=None
    for first in range(2,limit+1,d*d):
        # Scan at most d blocks per batch, plus a possible short last block.
        end=min(first+d*d,limit+1)
        stop=first+((end-first)//d)*d
        if stop>first:
            if f is None:
                for layer in levels([[i,1] for i in range(d)],n):
                    pass
                f=layer[0]
            xs=range(first,stop,d)
            for x,z in zip(xs,values(f,xs,n)):
                g=gcd(n,z)
                if 1<g<n:
                    return g
                if g==n:
                    for k in range(x,x+d):
                        if n%k==0:
                            return k
                    raise ArithmeticError('Inconsistent block product')
        for k in range(stop,end):
            if n%k==0:
                return k
    return None


def split_semiprime(n, max_block=4096):
    """With the promise n=p*q, stop immediately at the first proper split."""
    if not isinstance(n,int) or n<4: raise ValueError('Expected an integer >= 4')
    f=quick_split(n)
    if f is None:
        f=complete_split(n,max_block)
    if f is None:
        raise ValueError('Input is prime')
    return tuple(sorted((f,n//f)))


def factor(n,max_block=4096):
    """Return sorted prime factors with multiplicities, with an empty list for 1.

    The second stage has exponential cost in bit length. On large inputs call
    quick_split alone for a bounded test, or plan resources for the full search.
    """
    if not isinstance(n,int) or n<1:
        raise ValueError('Expected a positive integer')
    pending=[] if n==1 else [n]
    result=[]
    while pending:
        m=pending.pop()
        f=quick_split(m)
        if f is None:
            f=complete_split(m,max_block)
        if f is None:
            result.append(m)
        else:
            assert 1<f<m and m%f==0
            pending.extend([f,m//f])
    return sorted(result)
