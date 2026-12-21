"""Independent rational check using center data, Fourier shifts and wall shape differentiation."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import sys

@lru_cache(None)
def powers(n, j, H, N):
    # base trace of t**(n-j) x**j
    a=[1]+[0]*N
    for s in range(n):
        p=[0]+a[:N]
        for i,k in enumerate(a):
            if k:
                for m,h in H:
                    if i+m<=N: p[i+m]+=k*h*(-1 if s<j else 1)
        a=p
    return a

def recursion(B, a, source, N, shift=0, jet=None, override=None):
    # two Fourier channels. 0 = value, 1 = first derivative for a single H_jet.
    H=tuple((override or {3:F(1,2),4:-F(1,48),5:F(B,30)}).items())
    poly=[{},{}]
    obs={}
    center={}
    for n in range(2,N+1):
        harmon=[comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2)]
        for d in range(1+int(jet is not None)):
            C=poly[d]
            Y=F(1,4)-(a+d*shift)**2
            for j in range(2,n+1,2):
                z=(n-j+2)*(n-j+1)*C.get((n,j-2),0)
                z+=sum(((-1)**l*(l+1)*Y+B*(l==0))*C.get((n-2-l,j-2),0)
                       for l in range(n-j+1))
                if z:C[n,j]=-F(z,j*(j-1))
            T=sum(v*powers(m,j,H,N)[n] for (m,j),v in C.items())
            if d and n>=jet:
                for (m,j),v in poly[0].items():
                    if m>j:T+=v*(m-j)*powers(m-1,j,H,N)[n-jet]
                    if j:T-=v*j*powers(m-1,j-1,H,N)[n-jet]
            obs[n,d]=T
            c=-F(T,sum(harmon)) if sum(harmon) else (source.get(n,0) if not d else 0)
            center[n,d]=c
            if c:
                for k,h in enumerate(harmon):C[n,2*k]=C.get((n,2*k),0)+h*c
    return obs,center

def first():
    # Pure center data: polynomial degree <=4 separately in B and the angular multiplier.
    for B in range(5):
        for a in range(5):
            o,c=recursion(B,a,{2:1},10)
            assert o[2,0]==o[6,0]==0
            assert not a==0 or (c[3,0]==c[5,0]==0 and c[4,0]/2==F(1,4)-(B+F(1,4))/24)
            expect=(-F(143,51840)+F(2881,15120)*B-F(407,14175)*B**2+F(2,567)*B**3
               -a**2*(F(1,48)-F(158,945)*B+F(4,567)*B**2)
               +a**4*(F(1,405)+F(2,567)*B))
            assert o[10,0]==expect,(B,a,o[10,0],expect)
            q,_=recursion(B,a,{6:1},10)
            assert q[10,0]==-F(128,105)*B
    # At residual degree ten H6,..,H9 occur at most once, and leave <=3 radial orders.
    for B in (0,1):
        for a in (0,1,2):
            for j in (0,1,2):
                for jet in range(6,10):
                    o,c=recursion(B,a,{2:1},10,j,jet)
                    K={6:-2,7:1}.get(jet,0)
                    expect={6:F(1,18),7:-F(1+4*B,9),8:0,9:4}[jet]+K*F(-2*j**2-4*a*j+4*a**2,9)
                    assert o[10,1]==expect,(jet,B,a,j,o[10,1],expect)
    print('T1-T5: degree 6 compatibility, all degree 10 blocks and angular product terms agree.')
    import sympy as s
    y,B=s.symbols('y B')
    H=y**3/2-y**4/48+B*y**5/30
    w=2*y+2*H+2*y**2+2*H**2
    v=s.series((y-H)/s.sqrt(1+w),y,0,6).removeO()
    p=v+v**2+s.Rational(11,6)*v**3+s.Rational(95,24)*v**4+(B/15+s.Rational(1189,120))*v**5
    assert s.series(s.log(1+w)/2-p,y,0,6).removeO().expand()==0
    print('T9: radial logarithmic 5-jet agrees.')
if __name__=='__main__':first()
