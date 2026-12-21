"""Exact Laurent check for the paired sixth-order transport.
Coordinates P=p/sqrt(2), Q=q/sqrt(2), z=P+iQ.
All values are fractions over the rational Gaussian field.
"""
from fractions import Fraction as F
from math import comb
from functools import lru_cache

def z(a=0,b=0): return F(a),F(b)
Z=z(); O=z(1); I=z(0,1)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def powi(e):return (O,I,z(-1),z(0,-1))[e%4]
def put(L,key,val):L[key]=add(L.get(key,Z),val)
def sumz(it):
    a=Z
    for t in it:a=add(a,t)
    return a
def genbin(e,n):
    if n<0:return 0
    t=1
    for j in range(n):t=t*(e-j)//(j+1)
    return t
def extend(A,B):return {k:A.get(k,F(0))+B.get(k,F(0)) for k in set(A)|set(B)}
def times(A,B,bound=5):
    H={}
    for k,x in A.items():
        for l,y in B.items():
            if k+l<=bound:H[k+l]=H.get(k+l,F(0))+x*y
    return H

# Five-jet in scaled variables at zero wave number.
h={2:F(1,2),3:F(-1,48)}
hprime={k:(k+1)*v for k,v in h.items()}
metric=extend({0:F(1)},times(hprime,hprime))
hpows=[{0:F(1)}]
for _ in range(3):hpows.append(times(hpows[-1],h))

@lru_cache(None)
def trace_monomial(a,b,j):
    if j<0:return Z
    assert j<=5
    return sumz(mul(powi(n),z(H.get(j,0)*sum(
         (-1)**(n-l)*genbin(a,l)*genbin(b,n-l) for l in range(n+1))))
        for n,H in enumerate(hpows))

def trace(A,n):
    v=sumz(mul(val,trace_monomial(a,b,n-a-b)) for (a,b),val in A.items() if n>=a+b)
    assert v[1]==0
    return v[0]

def diffQ(A):
    B={}
    for (a,b),v in A.items():
        if a:put(B,(a-1,b),mul(v,z(0,a)))
        if b:put(B,(a,b-1),mul(v,z(0,-b)))
    return B

@lru_cache(None)
def tl(j):
    if j==0:return {(0,0):O}
    B={}
    for (a,b),v in tl(j-1).items():
        put(B,(a+1,b),mul(v,z(F(1,2),F(-1,2))))
        put(B,(a,b+1),mul(v,z(F(1,2),F(1,2))))
    return B

def even_harmonic(n):
    if n%4==2:return {}
    # Re z^n + Re(i bar z)^n has equal traces on axes.
    a=add(O,powi(-n));b=add(O,powi(n))
    d=2 if n%4==0 else 1
    return {(n,0):mul(z(F(1,2*d)),a),(0,n):mul(z(F(1,2*d)),b)}

@lru_cache(None)
def derivative(k,n0):
    A={}
    m=abs(n0)
    A[n0]={(n0,0):z(0,F(-n0,2*m)),(0,n0):z(0,F(n0,2*m))}
    for n in range(n0+1,n0+6):
        T={}
        for j in range(n-n0-1):
            ell=2*(F(1,4)-k*k)*(-1)**j*(j+1)
            for (a,b),v in A[n-2-j].items():
                for (p,q),w in tl(j).items():
                    aa=a+p+1;bb=b+q+1
                    assert aa*bb!=0
                    put(T,(aa,bb),mul(mul(v,w),z(-ell/(4*aa*bb))))
        A[n]=T
        s=sum(trace(B,n) for B in A.values())
        if n%4==2:assert s==0,(k,n0,n,s)
        else:
            for key,v in even_harmonic(n).items():put(T,key,mul(v,z(-s)))
    return {j:sum(trace(diffQ(B),n0-1+j) for B in A.values()) for j in range(6)}

def density(k,l):
    return times(metric,times(derivative(k,2),derivative(l,-6)))

def projected(j,n):
    assert n%2==1
    return [density(1,l).get(j,0)-density(0,n).get(j,0) for l in [n-1,n+1]]

if __name__=='__main__':
    for k,l in [(0,1),(1,0),(1,2)]:print(k,l,density(k,l))
    for j in (2,3,5):
        for n in (1,3,5):
            a,b=projected(j,n)
            print('order',j,'frequency',n,'pair',a,b,'weighted',a+(F(n)+F(1,3))/(F(n)-F(1,3))*b)

