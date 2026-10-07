from decimal import Decimal as D, getcontext, ROUND_CEILING
from fractions import Fraction as F
from pathlib import Path
import math,json,time,sys
p=Path(__file__).resolve().parent
getcontext().prec=100
getcontext().rounding=ROUND_CEILING
U=D('1e-70')
TINY=D('1e-300')

def norm(z):return abs(z[0])+abs(z[1])
def pa(a,b):return (a[0]+b[0],a[1]+b[1])
def pn(a):return (-a[0],-a[1])
def ps(a,b):return pa(a,pn(b))
def pm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pi(a):
    h=a[0]*a[0]+a[1]*a[1]
    return (a[0]/h,-a[1]/h)
def pd(a,b):return pm(a,pi(b))
ZERO=(D(0),D(0));ONE=(D(1),D(0))

class B:
    __slots__=('z','r')
    def __init__(self,a=0,b=0,r=0):self.z=(D(a),D(b));self.r=D(r)
    @classmethod
    def make(cls,z,r=0):return cls(z[0],z[1],r)
    def size(self):return norm(self.z)+self.r
    def __add__(a,b):
        if not isinstance(b,B):b=B(b)
        return B.make(pa(a.z,b.z),a.r+b.r+U*(norm(a.z)+norm(b.z)+TINY))
    __radd__=__add__
    def __neg__(a):return B.make(pn(a.z),a.r)
    def __sub__(a,b):return a+-b if isinstance(b,B) else a+B(-b)
    def __rsub__(a,b):return B(b)+-a
    def __mul__(a,b):
        if not isinstance(b,B):b=B(b)
        na,nb=norm(a.z),norm(b.z)
        return B.make(pm(a.z,b.z),na*b.r+nb*a.r+a.r*b.r+U*(na*nb+TINY))
    __rmul__=__mul__
    def inv(a):
        z=pi(a.z);v=norm(z)*(1+U)
        assert v*a.r<D('.01')
        return B.make(z,4*v*v*a.r+U*(v+TINY))
    def __truediv__(a,b):return a*(b if isinstance(b,B) else B(b)).inv()
    def __rtruediv__(a,b):return B(b)*a.inv()
    def rot(a,j):
        j%=4;x,y=a.z
        z=[(x,y),(-y,x),(-x,-y),(y,-x)][j]
        return B.make(z,a.r)
    def real(a):return B(a.z[0],0,a.r)
    def imag(a):return B(a.z[1],0,a.r)

def frac(n,d=1):
    q=D(n)/D(d)
    return B(q,0,U*(abs(q)+TINY))

def ei_point(x):
    x=x if isinstance(x,B) else B(x)
    term=B(1);s=B(1)
    for n in range(1,201):
        term=(term*x).rot(1)/n;s=s+term
    tail=2*(term*x/201).size()
    return B.make(s.z,s.r+tail)

def ei(x):
    x=x if isinstance(x,B) else B(x)
    v=ei_point(B.make(x.z))
    if x.r:
        assert abs(x.z[1])+x.r<D('.1')
        v.r+=4*x.r
    return v


def js(a,N):
    pref=B(1);out=[]
    for l in range(N):
        if l:pref=pref*a/(2*l+1)
        s=B(1);term=B(1)
        for j in range(1,101):
            term=term*(-a*a)/(2*j*(2*l+2*j+1));s=s+term
        tail=2*(term*(-a*a)/(202*(2*l+203))).size()
        out.append(pref*B.make(s.z,s.r+tail))
    return out

def hs(a,N):
    a=a if isinstance(a,B) else B(a)
    e=ei(a);v=[e.rot(3)/a,-e*(a+B(0,1))/(a*a)]
    for l in range(1,N):v.append(v[-1]*(2*l+1)/a-v[-2])
    return v

def legs(x,N):
    a=[B(1),x];b=[B(0),B(1)]
    for l in range(1,N):
        a.append(((2*l+1)*x*a[-1]-l*a[-2])/(l+1))
        b.append(((2*l+1)*(a[-2]+x*b[-1])-l*b[-2])/(l+1))
    return a,b

def invert(A):
    n=len(A);v=[list(row)+[ONE if i==j else ZERO for j in range(n)] for i,row in enumerate(A)]
    for k in range(n):
        j=max(range(k,n),key=lambda j:norm(v[j][k]));v[k],v[j]=v[j],v[k]
        inv=pi(v[k][k])
        for j in range(k,2*n):v[k][j]=pm(v[k][j],inv)
        for i in range(n):
            if i==k:continue
            f=v[i][k]
            for j in range(k,2*n):v[i][j]=ps(v[i][j],pm(f,v[k][j]))
    return [row[n:] for row in v]

def cert_inverse(A):
    n=len(A);mid=[[v.z for v in row] for row in A];inv=invert(mid)
    beta=max(sum(norm(inv[i][j]) for i in range(n)) for j in range(n))
    cols=[D(0)]*n
    for i in range(n):
        for j in range(n):
            s=ZERO;r=D(0);work=D(0)
            for k in range(n):
                s=pa(s,pm(inv[i][k],A[k][j].z))
                r+=norm(inv[i][k])*A[k][j].r
                work+=norm(inv[i][k])*norm(A[k][j].z)
            z=ps(ONE if i==j else ZERO,s)
            cols[j]+=norm(z)+r+U*(n+2)*(work+1)
    q=max(cols)
    return inv,beta,q

def mv(A,b):
    return [sum_points(pm(v,w) for v,w in zip(row,b)) for row in A]
def sum_points(seq):
    s=ZERO
    for z in seq:s=pa(s,z)
    return s

