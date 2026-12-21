"""Second exact recurrence in (U,V)=(u,a)/(sqrt(2)*b), with face and swap constraints.
This only reuses the rational differential-polynomial data type and independent symbols
of edge-ten.py. All PDE and wall equations below are solved in the other variables.
"""
from pathlib import Path
from runpy import run_path
from math import comb
from fractions import Fraction as F

d=run_path(str(Path(__file__).with_name('edge-ten.py')))
P,A,L,B,H,H6,H7,H9=[d[k] for k in ('P','A','L','B','H','H6','H7','H9')]

K=H7-2*H6
A2=A.drv().drv()
T4=(A*(-F(143,51840)+B*F(2881,15120)-B*B*F(407,14175)+B*B*B*F(2,567))
    +A2*(F(1,48)-B*F(158,945)+B*B*F(4,567))
    +A2.drv().drv()*(F(1,405)+B*F(2,567))
    +A*(4*H9+H6/18-(1+4*B)*H7/9)
    +(2*A*K.drv().drv()+4*A.drv()*K.drv()-4*A2*K)/9-B*L*F(128,105))

def wall_power(n,j):
    # [U^n] H(U)^j
    if j==0:return P(int(n==0))
    if n<3*j:return P()
    return sum((hk*wall_power(n-k,j-1) for k,hk in H.items() if k<=n),P())

def rhs(n):
    # Degree n-2 of -2(B+(Y)/(1+U+V)^2) W in powers of V
    r=[P() for _ in range(n-1)]
    for k in range(n-1):
        if n-2-k not in W:continue
        for j,c in enumerate(W[n-2-k]):
            v=-2*((-1)**k*(k+1)*(c.drv().drv()+c/4)+(B*c if k==0 else 0))
            for i in range(k+1):
                r[j+i]+=comb(k,i)*v
    return r

def poly(n,w0,w1,r):
    w=[w0,w1]
    for j in range(n-1):
        w.append((r[j]-(n-j)*(n-j-1)*w[j])/((j+1)*(j+2)))
    return w

W={}
for n in range(2,11):
    previous=sum((c*wall_power(n-l+j,j) for l,w in W.items()
                  for j,c in enumerate(w)),P())
    r=rhs(n)
    w0=-previous
    if n%4==2:
        # Swapping the coordinates fixes the value on the ray V=0.
        w0=poly(n,P(),P(),r)[n]/2
        T=w0+previous
        if n<10: assert not T
        else: assert T==T4, str(T-T4)
        print("resonant",n,"trace",T)
    v=poly(n,w0,P(),r)
    D=poly(n,F(0),F(1),[F(0)]*(n-1))
    if n%4==2:
        w1=(2**n*{2:A,6:L,10:P()}[n]-sum(v,P()))/sum(D)
    elif n%2:
        w1=(w0-v[n])/D[n]
    else:
        w1=v[n-1]/(1-D[n-1])
    W[n]=poly(n,w0,w1,r)
    assert W[n]==W[n][::-1]

print("complete differential polynomial agrees with T4")
