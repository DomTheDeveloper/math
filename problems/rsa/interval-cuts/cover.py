"""Integer upper bounds for the number of guaranteed local decisions needed.
Counts compressed bands only. No candidate lists, large lattices or hidden factors."""
from math import log2,ceil
from pathlib import Path
import csv
P=Path(__file__).parent
M=32
# Build a conservative 8-bit fractional exponent table with only integer square roots.
from math import isqrt
def lower_exp(h):
    v=1<<(64*256+h)
    for _ in range(8):v=isqrt(v)
    assert v**256<=1<<(64*256+h)<(v+1)**256
    return v
F=[lower_exp(h) for h in range(256)]
def cell_radius(n,t,j,k):
    # q >= 2^j * (1+k/M) >= 2^(j+k/M).
    # Maximize 2 d (j+k/M)/t - n d(d+1)/(t(t+1)) over 1<=d<=t.
    v=j*M+k
    d=max(1,min(t,v*(t+1)//(n*M)))
    den=M*t*(t+1)
    def e(a):return 2*v*a*(t+1)-n*M*a*(a+1)
    assert (d==1 or e(d)>=e(d-1)) and (d==t or e(d)>=e(d+1))
    a,h=divmod(256*e(d)//den,256)
    # Constant from the note. For t>=512 it exceeds 31/100.
    y=31*t*F[h]
    rr=(y<<max(a,0))//(100<<(64+max(-a,0)))
    return d,rr
def bands(n,t):
    assert n>=64 and t>=512 and t*t<2**(n-1)
    stop=1<<((n+1)//2)
    # Singleton coverage through 31. Clipping to floor(sqrt(N)) only reduces sizes.
    yield 3,31,1,1,29
    for j in range(5,(n+1)//2):
        length=(1<<j)//M
        for k in range(M):
            L=length*(M+k);U=L+length-1
            d,R=cell_radius(n,t,j,k)
            width=2*R+1
            yield L,U,d,width,(length+width-1)//width
    assert U+1==stop
def count(n,t):
    c=0;left=3
    for L,U,d,w,num in bands(n,t):
        assert left==L and 1<=d<=t and w>0 and w%2 and (num-1)*w<U-L+1<=num*w
        left=U+1;c+=num
    return c
def locate(n,t,idx):
    for L,U,d,w,num in bands(n,t):
        if idx<num:return L+idx*w,min(U,L+(idx+1)*w-1),d
        idx-=num
    raise IndexError
def main():
    out=[]
    for n,T in [(2048,[512,1024,2048,4096,16384,65536,262144,524288]),(4096,[512,1024,2048,4096,8192]),(8192,[512,1024,2048,4096,8192]),(16384,[16384])]:
        for t in T:
            z=count(n,t)
            bits=(z-1).bit_length()
            rem=(z+(1<<500)-1)>>500 if n==2048 else ''
            print(n,t,round(log2(z)-n//4,6),'relative to quarter',bits,'cuts. Cells after 500:',rem,flush=True)
            out.append(dict(n=n,t=t,dimension=t+1,cells=z,threshold_bits=bits,after_500=rem))
    with (P/'results/Cover.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
if __name__=='__main__':main()
