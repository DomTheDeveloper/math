"""Integer prime-sum experiment, Python 3.10+ standard library.
Inputs are promised products of two distinct primes. A miss ends the bounded search.
"""
from dataclasses import dataclass
from math import isqrt

def ceil_sqrt(n):
    a=isqrt(n)
    return a+(a*a<n)

def lift_one(roots,step,n):
    """Lift roots of odd n from step to twice step."""
    mask=2*step-1
    return [u for r in roots for u in (r,r+step) if ((u*u-n)&mask)==0]

def odd_roots(n,k):
    """All roots of odd n modulo 2^k, using precision doubling."""
    if k<0 or n%2==0:raise ValueError('odd n and nonnegative k required')
    if k<=2:return [r for r in range(1<<k) if (r*r-n)%(1<<k)==0]
    if n%8!=1:return []
    m,r=3,1
    while m<k:
        k2=min(2*m-2,k)
        mod=1<<(k2-m)
        t=(((n-r*r)>>m)*pow(r,-1,mod))%mod
        r+=t<<(m-1)
        m=k2
    step=1<<k
    return sorted({(a+e)%step for a in (r,-r) for e in (0,step//2)})

def root_progressions(a,k):
    """Return (period, residues) for y^2 = a modulo 2^k. At most four classes."""
    if k<0: raise ValueError('negative bit length')
    a%=1<<k
    if a==0:return 1<<((k+1)//2),[0]
    v=(a&-a).bit_length()-1
    if v%2:return 1,[]
    t=v//2
    rs=odd_roots(a>>v,k-v)
    return 1<<(k-t),[r<<t for r in rs]

@dataclass(frozen=True)
class State:
    """A high prefix and low suffix of an odd b-bit product. Bits never overlap."""
    b:int
    head:int=1
    h:int=1
    tail:int=1
    k:int=1

    def __post_init__(self):
        if not (1<=self.h and 1<=self.k and self.h+self.k<=self.b and
                self.head.bit_length()==self.h and 0<self.tail<1<<self.k and self.tail%2):
            raise ValueError('bad bit constraints')

    def reveal(self,side,bit):
        if self.h+self.k>=self.b or bit not in (0,1):
            raise ValueError('invalid new bit')
        if side=='high':
            return State(self.b,2*self.head+bit,self.h+1,self.tail,self.k)
        if side=='low':
            return State(self.b,self.head,self.h,self.tail+(bit<<self.k),self.k+1)
        raise ValueError('expected high or low')

    def interval(self):
        L=self.head<<(self.b-self.h)
        return L,L+(1<<(self.b-self.h))-1

    def product(self):
        if self.h+self.k!=self.b:raise ValueError('unread bits remain')
        return (self.head<<self.k)+self.tail

    def coefficient(self,s):
        """Count integer pairs a>c>=2 matching visible bits and summing to s."""
        if s<6 or s%2 or s.bit_length()>self.b:return 0
        x=s//2
        L,U=self.interval()
        if x*x<=L:return 0
        lo=max(1,ceil_sqrt(max(0,x*x-U)))
        hi=min(x-2,isqrt(x*x-L))
        if hi<lo:return 0
        period,rs=root_progressions(x*x-self.tail,self.k)
        return sum((hi-r)//period-(lo-1-r)//period for r in rs)

    def contains(self,s):
        return self.coefficient(s)>0

def read_both_ends(n):
    """Start with both endpoint bits known. Alternate high and low reveals."""
    if n<5 or not n%2:raise ValueError('use an odd product')
    st=State(n.bit_length())
    for i in range(st.b-2):
        if i%2:st=st.reveal('low',(n>>st.k)&1)
        else:st=st.reveal('high',(n>>(st.b-st.h-1))&1)
    return st

@dataclass(frozen=True)
class Result:
    total:int|None
    candidate_tests:int
    last_layer:int
    def pair(self,n):
        if self.total is None:return None
        d=isqrt(self.total**2-4*n)
        p,q=(self.total+d)//2,(self.total-d)//2
        if p*q!=n or not p>q>=2:raise ArithmeticError('invalid result')
        return p,q

def test_layer(n,a,K,j,roots,tests):
    step=1<<(2*j)
    stop=min((n+9)//6+1,a+K*step)
    for r in roots:
        for x in range(a+(r-a)%step,stop,step):
            tests+=1
            y=isqrt(x*x-n)
            if y>=1 and x-y>=2 and y*y==x*x-n:
                return Result(2*x,tests,j)
    return Result(None,tests,j)

def extract(n,K=1,*,priority=True):
    """Polynomial for polynomial K. No fallback to general factoring.
    For odd n=p*q, x=(p+q)/2, y=(p-q)/2 and v=v2(y), success iff
    x-ceil_sqrt(n) < K*4**v. Inputs are n and a search budget K only.
    The priority shortcut first tries the layer dictated by the bit length.
    """
    if type(K) is not int or K<1 or n<6:raise ValueError('invalid input')
    if not n%2:return Result(n//2+2,0,-1)
    a=ceil_sqrt(n)
    b=n.bit_length()
    fast=(b+3)//4 if priority else -1
    answer=Result(None,0,0)
    if priority:
        answer=test_layer(n,a,K,fast,odd_roots(n,2*fast),0)
        if answer.total is not None:return answer
    step,rs=1,[0]
    for j in range(b):
        if not rs:break
        if j!=fast:
            answer=test_layer(n,a,K,j,rs,answer.candidate_tests)
            if answer.total is not None:return answer
        for _ in range(2):
            rs=lift_one(rs,step,n)
            step*=2
    return answer
