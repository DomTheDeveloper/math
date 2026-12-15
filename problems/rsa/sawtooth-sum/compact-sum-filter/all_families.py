"""Recover the prime sum for a promised product of two distinct primes.
No factor is input. The complete search can take exponential time in bit length.
"""
from dataclasses import dataclass
from math import gcd, isqrt
from sum_filter import ceil_sqrt, odd_roots, extract

@dataclass(frozen=True)
class Outcome:
    total: int | None
    method: str
    tests: int
    detail: tuple = ()

    def pair(self,n):
        if self.total is None:return None
        return recover(n,self.total)

def recover(n,s):
    """Return the only possible nontrivial ordered pair for this sum."""
    z=s*s-4*n
    if z<=0:return None
    d=isqrt(z)
    if d*d!=z or (s-d)%2 or s-d<4:return None
    return (s+d)//2,(s-d)//2

def ceil_cuberoot(n):
    a,b=0,1<<((n.bit_length()+2)//3)
    while a+1<b:
        m=(a+b)//2
        if m*m*m<n:a=m
        else:b=m
    return b

def ceiling_prime_power(n,base):
    j,d=0,1
    while d<n:
        d*=base
        j+=1
    return j,d

def roots3(n,j):
    """One root of 4n modulo 3**j for 3 not dividing n, or None."""
    if j==0:return 0
    if n%3!=1:return None
    r,m=1,1
    while m<j:
        m=min(j,2*m)
        mod=3**m
        r=(r-(r*r-4*n)*pow(2*r,-1,mod))%mod
    return r

def menu(n,T,*,all_moduli=False):
    """Use minimal j giving 2^i 3^j>=T, or all moduli <=T in variable mode."""
    top=(T-1).bit_length()
    first=min(top,n.bit_length()//4+1)
    j,d=ceiling_prime_power(T,3)
    root=roots3(n,j)
    r2=odd_roots(n,max(0,top-2))
    def choices(i,m,t):
        a=(n+1)%m
        b=(n+1)%t
        if i<5:
            ls=[s for s in range(m) if (s*s-4*n)%m==0]
        elif not r2 or n%8!=1:
            ls=[]
        else:
            # S=2x and x^2=n mod 2^(i-2). Include both lifts.
            z=2*r2[0]
            ls=[(w+k*(m//4))%m for w in (z,-z) for k in range(4)]
        rs=[] if root is None else [root%t,(-root)%t]
        return tuple(dict.fromkeys([a]+ls)),tuple(dict.fromkeys([b]+rs))
    if all_moduli:
        # In variable-window mode, enumerate every 2^i 3^j <= T.
        for i in range(T.bit_length()):
            m=1<<i
            jj,tt=0,1
            while m*tt<=T:
                yield i,m,jj,tt,*choices(i,m,tt)
                jj+=1
                tt*=3
        return
    for i in dict.fromkeys((top,first)):
        m=1<<i
        jj,tt=ceiling_prime_power((T+m-1)//m,3)
        yield i,m,jj,tt,*choices(i,m,tt)
    for i in range(top+1):
        m=1<<i
        while j and (d//3)*m>=T:
            d//=3
            j-=1
        if i!=top and i!=first:
            yield i,m,j,d,*choices(i,m,d)

def mixed(n,K=1,width=None):
    """Default width ceil(sqrt(n)/8) includes every case p<2q. No balance
    assumption is used to accept. K bounds the tests per progression.
    """
    if n<6 or type(K)!=int or K<1:raise ValueError("bad input")
    for g in (2,3):
        if n%g==0:return Outcome(g+n//g,"small",1,(g,))
    if width is None:width=(ceil_sqrt(n)+7)//8
    if type(width)!=int or width<1:raise ValueError("bad width")
    A=ceil_sqrt(4*n)
    T=(width+K-1)//K
    tests=0
    for i,m,j,t,R,S in menu(n,T):
        D=m*t
        inv=pow(m,-1,t) if t>1 else 0
        for r in R:
            for s in S:
                c=r+m*(((s-r)*inv)%t)
                for total in range(A+(c-A)%D,A+width,D):
                    tests+=1
                    if recover(n,total):return Outcome(total,"mixed",tests,(i,j))
    return Outcome(None,"miss",tests)

def variable_window(n,K=1,*,shortcut=True):
    """For gcd(N,6)=1, succeeds iff S - ceil(2 sqrt(N)) < K L.
    L is the 2,3-smooth part of lcm((p-q)^2,(p-1)(q-1)).
    The O(b^2) modulus pairs can be costly on large examples.
    """
    if n<6 or type(K)!=int or K<1:raise ValueError("bad input")
    if shortcut or gcd(n,6)>1:
        early=solve(n,K,complete=False)
        if early.total is not None:return early
    A=ceil_sqrt(4*n)
    tests=0
    for i,m,j,t,R,S in menu(n,n,all_moduli=True):
        D=m*t
        inv=pow(m,-1,t) if t>1 else 0
        stop=min(A+K*D,n//5+6)
        for r in R:
            for s in S:
                c=r+m*(((s-r)*inv)%t)
                for total in range(A+(c-A)%D,stop,D):
                    tests+=1
                    if recover(n,total):return Outcome(total,"variable",tests,(i,j))
    return Outcome(None,"miss",tests)

def complete_search(n):
    """Lehman's weighted difference-of-squares method with integer endpoints.
    Complete on the promised domain. Large inputs can require infeasible work.
    """
    if n<6:raise ValueError("expected product of distinct primes")
    B=ceil_cuberoot(n)
    checks=0
    if n%2==0:return Outcome(2+n//2,"trial",1,(2,))
    for g in range(3,B+1,2):
        checks+=1
        if n%g==0:return Outcome(g+n//g,"trial",checks,(g,))
    for k in range(1,B+1):
        M=4*k*n
        lo=ceil_sqrt(M)
        hi=isqrt(M+(B-1)**2)
        # A coprime witness has odd sum for even k. Otherwise both terms are odd.
        step,res=(2,1) if k%2==0 else (4,k*n+1)
        for t in range(lo+(res-lo)%step,hi+1,step):
            checks+=1
            d=isqrt(t*t-M)
            if d*d!=t*t-M:continue
            g=gcd(t+d,n)
            if 1<g<n:return Outcome(g+n//g,"weighted",checks,(k,t,d))
    raise ValueError("no witness found, check the distinct-prime promise")

def solve(n,K=1,*,complete=True):
    """Use mixed and original rules first. A complete run may be very long.
    tests reports checks for the returning stage. A miss is never a proof of primality.
    """
    r=mixed(n,K)
    if r.total is not None:return r
    s=extract(n,K)
    if s.total is not None:return Outcome(s.total,"gap",s.candidate_tests,(s.last_layer,))
    if not complete:return Outcome(None,"miss",r.tests+s.candidate_tests)
    return complete_search(n)

if __name__=="__main__":
    import argparse
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('N',type=int,help="promised product of two distinct primes")
    cli.add_argument('--budget',type=int,default=1)
    method=cli.add_mutually_exclusive_group()
    method.add_argument('--variable',action='store_true',help='try all smooth moduli up to N, no complete fallback')
    method.add_argument('--bounded',action='store_true',help='stop after the restricted tests')
    opt=cli.parse_args()
    res=variable_window(opt.N,opt.budget) if opt.variable else solve(opt.N,opt.budget,complete=not opt.bounded)
    if res.total is None:print('Bounded search missed')
    else:
        print("S =",res.total)
        print("p, q =",res.pair(opt.N))
        print("Returning stage =",res.method)
