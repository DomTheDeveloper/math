"""Exact threshold experiments for small synthetic odd products only."""
from math import isqrt,gcd
from time import perf_counter_ns
from flint import fmpz_mod_poly_ctx
from gmpy2 import jacobi,mpz
def public(n):
    assert 15<=n<2**65 and n%2
    lo=isqrt(4*n)+1;lo+=(n+1-lo)%4
    hi=n//3+3;hi-=(hi-n-1)%4
    return lo,hi,(isqrt(n)-1)//2
def below(n,t):
    # Number of odd integers d starting at 3 with d<=sqrt(N) and d+N/d>t.
    if t<0 or t*t<4*n:return (isqrt(n)-1)//2
    m=(t-1-isqrt(t*t-4*n))//2
    return max(0,(m-1)//2)
def prod_tree(factors):
    while len(factors)>1:
        factors=[factors[i]*factors[i+1] for i in range(0,len(factors)-1,2)]+(factors[-1:] if len(factors)%2 else [])
    return factors[0]
class Product:
    def __init__(self,n):
        self.n=n; self.R=fmpz_mod_poly_ctx(n); self.poly={}
        self.made=self.evals=self.small=0
    def polynomial(self,b):
        if b not in self.poly:
            x=self.R.gen()
            self.poly[b]=prod_tree([x+2*j for j in range(b)])
            self.made+=b
        return self.poly[b]
    def batches(self,start,length,b):
        # Overlap the last full block at the right boundary. Zero tests tolerate duplication.
        assert length>=b and start>=0
        count=(length+b-1)//b
        pts=[3+2*(start+min(k*b,length-b)) for k in range(count)]
        self.evals+=count
        return self.polynomial(b).multipoint_evaluate(pts)
    def residue(self,start,C):
        if C==0:return 1
        if C<=64:
            self.small+=C
            t=1
            for i in range(start,start+C):t=(t*(3+2*i))%self.n
            return t
        b=1<<((C.bit_length()-1)//2)
        prod=1
        for u in self.batches(start,C,b):prod=(prod*int(u))%self.n
        return prod
    def units(self):return self.made+self.evals+self.small
    def hit(self,start,C):
        return jacobi(self.residue(start,C),self.n)==0
class Hierarchy(Product):
    # A data structure answering prefix-existence tests. Partial blocks get expanded on demand.
    def __init__(self,n,D):
        super().__init__(n)
        self.nodes={}; self.D=D
    def prefix(self,m):
        if m<=0:return False
        if m>=self.D:return True
        start=0;C=self.D
        while True:
            if m<=start:return False
            if m>=start+C:return True
            if (start,C) not in self.nodes:
                if C<=64:
                    # First zero in the leaf. Only bit tests. No factor is read via gcd.
                    j=next(i for i in range(C) if jacobi(3+2*(start+i),self.n)==0)
                    self.small+=j+1
                    self.nodes[start,C]=start+j,1
                else:
                    b=1<<((C.bit_length()-1)//2)
                    values=self.batches(start,C,b)
                    j=next(i for i,v in enumerate(values) if jacobi(int(v),self.n)==0)
                    self.nodes[start,C]=start+min(j*b,C-b),b
            start,C=self.nodes[start,C]
def solve(n,mode,trace=False):
    # Expose only Boolean answers to the controller. The solver accepts no reference factors.
    t0=perf_counter_ns()
    s,h,D=public(n);L=0;U=D;cost=[];level=0
    hierarchy=mode.endswith('_index');key=mode.split('_')[0]
    P=Hierarchy(n,D) if hierarchy else Product(n)
    while (s<h if key=='sum' else U-L>1):
        start=perf_counter_ns();before=P.units()
        if key=='sum':
            threshold=s+4*((h-s)//8)
            m=below(n,threshold)
        else:
            m=(L+U)//2
            threshold=0
        k=min(U,max(L,m))
        if k==L:answer=False
        elif k==U:answer=True
        elif hierarchy:answer=P.prefix(k)
        else:answer=P.hit(L,k-L)
        if trace:
            cost.append((level+1,L,U,m,threshold,int(answer),k-L if L<k<U else 0,P.units()-before,perf_counter_ns()-start))
        if answer:
            U=k
            if key=='sum':s=threshold+4
        else:
            L=k
            if key=='sum':h=threshold
        level+=1
    if key=='sum':
        root=isqrt(s*s-4*n)
        q=(s-root)//2;assert root**2==s*s-4*n
    else:
        q=3+2*L;s=q+n//q
    assert q>1 and q*q<n and n%q==0 and s==q+n//q
    return q,s,level,P.units(),perf_counter_ns()-t0,cost
def fused(n):
    t0=perf_counter_ns()
    _,_,D=public(n)
    P=Product(n);z=P.residue(0,D)
    q=gcd(z,n)
    assert 1<q and q*q<n and n%q==0
    return q,q+n//q,1,P.units(),perf_counter_ns()-t0,[]
