"""Independent test of both static trace polynomials using interpolation in X."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
from sympy import interpolate, symbols, expand
X=symbols("X")
h={3:F(1,2),4:-F(1,48),7:F(119,2880),9:F(127,69120)}
@lru_cache(None)
def face(t,x,n):
    if n<0: return 0
    if not (t+x):return int(n==0)
    u,v,s=(t-1,x,1) if t else (t,x-1,-1)
    return face(u,v,n-1)+s*sum(a*face(u,v,n-j) for j,a in h.items())
def trace(start,nend,D):
    w={}
    for n in range(start,nend+1):
        w[n,0]=F(0)
        for j in range(2,n+1,2):
            a=(n-j+2)*(n-j+1)*w[n,j-2]
            a+=(D+F(1,4))*sum((1+k)*(-1)**k*w.get((n-k-2,j-2),0) for k in range(n-j+1))
            w[n,j]=-a/(j*(j-1))
        value=sum(c*face(l-j,j,n) for (l,j),c in w.items())
        if n==nend:return value
        f={j:comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2)}
        d=sum(f.values())
        if d==0:
            assert not value
            a=F(int(n==start))
        else:a=-value/d
        for j,k in f.items():w[n,j]+=k*a
for start in (2,6):
    # eight steps, each X costs at least two degrees. Degree at most four.
    poly=expand(interpolate([(x,trace(start,start+8,x)) for x in [0,-1,-4,-9,-16]],X))
    print(start+8,poly)
    assert expand(poly-((X+X**2)/405 if start==2 else F(64,9009)+F(244,45045)*X-F(4,1287)*X**2))==0
h0=F(8,3)
r=1-2*(h0+1+F(2,3))/(h0+1-F(2,3))
m=-(4*h0+2)*r-2*(h0+3)+F(2,3)
print("M.6 factors",r,m)
assert (r,m)==(-F(17,9),F(358,27))

