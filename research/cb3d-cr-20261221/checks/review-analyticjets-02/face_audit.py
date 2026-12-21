"""Real sine/cosine separation to relative order five. No Gaussian-rational code needed."""
from fractions import Fraction as Q
from math import comb
from functools import lru_cache
def inc(a,c,k,v):
    # c=0 cosine, 1 sine
    if c and k<0:v=-v
    if (not c or k) and v:
        key=(c,abs(k))
        a[key]=a.get(key,0)+v
def tilt(a):
    b={}
    for (c,k),v in a.items():
        for s in [1,-1]:
            inc(b,c,k+s,v/2)
            inc(b,1-c,k+s,v*s*(1-2*c)/2)
    return b
def tr(a,n,j):
    # w=Q/P. physical Q derivative needs (j+1) times coefficient at j+1.
    v=Q(0)
    for (c,k),x in a.items():
        for r in range(c,min(k,j)+1,2):
            if (j-r)%2:continue
            s=(n-k)//2
            assert 2*s==n-k
            coeff=Q(1)
            for i in range((j-r)//2):coeff*=Q(s-i,i+1)
            v+=x*(-1)**(r//2)*coeff*comb(k,r)
    return v
def ev(a,n,j,diff):
    W=[{0:1},{2:Q(1,2),3:-Q(1,48)},{4:Q(1,4),5:-Q(1,48)}]
    return sum(tr(a,n,i+diff)*(i+1 if diff else 1)*w.get(j,0) for i,w in enumerate(W))
@lru_cache(None)
def data(start,ang):
    tau=(-1)**(abs(start)//2+1)
    v=[{(1,abs(start)):Q(1)}]
    Y=Q(1,4)-ang**2
    for step in range(1,6):
        n=start+step
        a={}
        for j in range(step-1):
            rhs=v[step-2-j]
            for _ in range(j):rhs=tilt(rhs)
            for (c,k),x in rhs.items():
                if x:
                    assert abs(n)!=k
                    inc(a,c,k,x*(-2)*Y*(-1)**j*(j+1)/(n*n-k*k))
        v.append(a)
        b=-sum(ev(val,start+t,step-t,0) for t,val in enumerate(v))
        h=abs(n)
        if h%2:
            inc(a,0,h,b)
            inc(a,1,h,b*tau*(-1)**((h-1)//2))
        elif (-1)**(h//2)==tau:
            inc(a,0,h,b)
        else:
            # The relative 4 resonant residual does not enter relative 5.
            assert step==4
            if abs(start)<=6:assert not b
    return [sum(ev(v[t],start+t,j-t,1) for t in range(j+1)) for j in range(6)]
def prod(m,j,l,n):
    metric={0:1,4:Q(9,4),5:-Q(1,4)}
    return sum(d*data(2,j)[r]*data(-m,l)[n-i-r] for i,d in metric.items() for r in range(n-i+1))
def sixth():
    for n in (1,3):
        x,y=[prod(6,1,l,5)-prod(6,0,n,5) for l in (n-1,n+1)]
        print('J6 input',n,'differences',x,y,'period / ell(1)',(x+y*Q(3*n+1,3*n-1))*(Q(1,2) if n==1 else 1))
        if n==1:assert x+2*y==0
        if n==3:assert (x,y)==(Q(14,15),-Q(472,15)) and x+Q(5,4)*y==-Q(192,5)
if __name__=='__main__':sixth()
