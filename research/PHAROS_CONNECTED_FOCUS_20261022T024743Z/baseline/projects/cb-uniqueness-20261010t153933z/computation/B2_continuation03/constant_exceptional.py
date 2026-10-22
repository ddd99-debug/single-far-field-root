#!/usr/bin/env python3
"""Exact finite-jet algebra diagnostic; execute only with pharos compute.
Fixed finite jets, symbolic degree n. No physical realization or root search.
Both complex modes and every wall composition through order n+6 retained.
"""
import sympy as S
from sympy.polys.fields import field
from sympy.polys.domains import QQ_I
from pathlib import Path
from math import comb, factorial
K,n=field('n',QQ_I)
I=K.from_expr(S.I); zero=K.zero; one=K.one
Q=0
out=Path(__file__).resolve().parent

def val(x): return x if hasattr(x,'field') else K.from_expr(S.sympify(x))
class J:
    def __init__(self,a=0):
        if isinstance(a,J): self.v=a.v[:]
        elif isinstance(a,list): self.v=[val(x) for x in a]+[zero]*(Q+1-len(a))
        else: self.v=[val(a)]+[zero]*Q
    def __add__(self,b):
        b=J(b);return J([x+y for x,y in zip(self.v,b.v)])
    __radd__=__add__
    def __neg__(self): return J([-x for x in self.v])
    def __sub__(self,b):return self+-J(b)
    def __rsub__(self,b):return J(b)+-self
    def __mul__(self,b):
        b=J(b);return J([sum((self.v[k]*b.v[j-k] for k in range(j+1)),zero) for j in range(Q+1)])
    __rmul__=__mul__
    def inv(self):
        v=[one/self.v[0]]
        for j in range(1,Q+1):v.append(-sum((self.v[k]*v[j-k] for k in range(1,j+1)),zero)/self.v[0])
        return J(v)
    def __truediv__(self,b):return self*J(b).inv()
    def __rtruediv__(self,b):return J(b)*self.inv()
    def __pow__(self,k):
        z=J(1)
        for _ in range(k):z=z*self
        return z
    def d(self):return J([(j+1)*self.v[j+1] for j in range(Q)]+[zero])
    def low(self,k):return J(self.v[:k+1])

# A fixed generic diagnostic; these are algebraic jet symbols specialized to
# small rational data, not geometrically closed curves or actual sources.
t=J(2);x=J(1);y=J(2)
k=J(3)
a=J(1);e=J(-1);c=J(3);g=J(-2)
kc=x*x+y*y;vstar=k*k+kc/4-t*t
other=(-a*x+e*y)*(kc-9*t*t)/8+x*y*(kc/4-S.Rational(47,12)*t*t)/4
v=2*(a*e-other/vstar)
B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-a*e*t*t-t*t*x*y/2+v*t*t
w1={2:a,3:-v,4:c,5:-B+4,6:J(7),7:J(11)}
w2={2:e,3:v,4:g,5:J(4),6:J(-3),7:J(13)}
delta=w1[3]+w2[3]; ell=-t.d()/(2*t)-(n+1)*delta/t

def add(P,R):
    T=dict(P)
    for key,v in R.items():T[key]=T.get(key,J())+v
    return T

def scale(P,c):return {key:v*c for key,v in P.items()}

def mul(P,R):
    # R is geometric: keys (a,b) for z^a zbar^b.
    T={}
    for (eps,a,b),v in P.items():
        for (c,d),w in R.items():
            key=(eps,a+c,b+d);T[key]=T.get(key,J())+v*w
    return T

def gmul(P,R):
    T={}
    for (a,b),v in P.items():
        for (c,d),w in R.items():T[a+c,b+d]=T.get((a+c,b+d),J())+v*w
    return T

def gpow(P,j):
    T={(0,0):J(1)}
    for _ in range(j):T=gmul(T,P)
    return T
rho={(1,0):(x-I*y)/2,(0,1):(x+I*y)/2}
def gd(P):return {(a,b):v.d()-I*(a-b)*t*v for (a,b),v in P.items()}
beta=gd(rho);dbeta=gd(beta);kc=x*x+y*y

def D(P):return {(eps,a,b):v.d()+ell*v-I*(eps*n+a-b)*t*v for (eps,a,b),v in P.items()}

def L(P,m):
    d=D(P);dd=D(d)
    R=scale(mul(dd,gpow(rho,m)),m+1)
    R=add(R,scale(mul(P,gpow(rho,m)),(m+1)*kc/4))
    if m==0:R=add(R,scale(P,k*k))
    if m>=1:
        R=add(R,scale(mul(d,gmul(gpow(rho,m-1),beta)),m*(m+1)))
        R=add(R,scale(mul(P,gmul(gpow(rho,m-1),dbeta)),S.Rational(m*(m+1),4)))
    if m>=2:R=add(R,scale(mul(P,gmul(gpow(rho,m-2),gmul(beta,beta))),S.Rational(5*comb(m+1,3),4)))
    return R

def invlap(P):
    return {(eps,a+1,b+1):v/(4*((n+a+1)*(b+1) if eps==1 else (a+1)*(n+b+1))) for (eps,a,b),v in P.items()}

def harmonic(j,c=0,h=0):
    return {(1,j,0):J(c)/2+J(h)/(2*I),(-1,0,j):J(c)/2-J(h)/(2*I)}

def ray(P,i):return sum((v*(I**(a-b) if i else 1) for (eps,a,b),v in P.items()),J())

def choose(v,r):
    z=one
    for q in range(r):z=z*(v-q)/(q+1)
    return z

def transverse(P,i,r):
    R=J()
    for (eps,a,b),v in P.items():
        aa=n+a if eps==1 else K(a);bb=n+b if eps==-1 else K(b)
        c=sum((choose(aa,u)*choose(bb,r-u)*I**u*(-I)**(r-u) for u in range(r+1)),zero)
        R+=v*c*(I**(a-b) if i else 1)
    return R

def wpow(w,r,gap):
    ans={0:J(1)}
    for _ in range(r):
        tmp={}
        for d,v in ans.items():
            for a,c in w.items():
                if d+a-1<=gap:tmp[d+a-1]=tmp.get(d+a-1,J())+v*c
        ans=tmp
    return ans.get(gap,J())

def shifts(parts,j,i):
    R=J();wall=[w1,w2][i]
    for l,P in parts.items():
        gap=j-l
        for r in range(1,gap+1):R+=wpow(wall,r,gap)*transverse(P,i,r)
    return R

def forcing(parts,j):
    R={}
    for l,P in parts.items():
        if j-l>=2:R=add(R,scale(L(P,j-l-2),-1))
    return R

def reconstruct(parts,j,free=0):
    R=invlap(forcing(parts,j));b0=-shifts(parts,j,0);b1=-shifts(parts,j,1)
    c=b0-ray(R,0)
    if j%2:
        h=(b1-ray(R,1)-c*0)/(1 if j%4==1 else -1)
    else:h=J(free)
    P=add(R,harmonic(j,c,h))
    defect=ray(P,1)-b1
    return P,defect

parts={0:harmonic(0,h=1)}
for j in [1,2,3]:
    parts[j],defect=reconstruct(parts,j)
    print('FIRST',j,'row2test',defect.v[0]==0,flush=True)
R4=invlap(forcing(parts,4))
F4=(ray(R4,0)-ray(R4,1)+shifts(parts,4,0)-shifts(parts,4,1))/n
print('F4 local=',S.factor(F4.v[0].as_expr()),flush=True)
# z/A at s=0: the complete formula has the following exact degree dependence.
# The independent primitive values are P0=2,H0=3 and w0=1; Q0 and V0 are local.
a=w1[2];e=w2[2];b=w1[3];f=w2[3]
V=(a*e).d()/t+(a.d()*x-e.d()*y)/(2*t)+(b.d()-f.d())/(4*t) \
  +delta/(t*t)*(2*a*e+a*x-e*y+(b-f)/2-x*y/2)+3*(a*y+e*x)/2+(x*x-y*y)/2
q0=(a*a-e*e).v[0]/2
z0=zero
u=J(z0)
forcing_z=-n*(n+3)/(n+2)*F4/t
for r in range(Q):
    rhs=forcing_z-2*delta/t*u
    u.v[r+1]=rhs.v[r]/(r+1)
parts[2]=add(parts[2],harmonic(2,h=u))
for j in [3,4,5]:
    parts[j],defect=reconstruct(parts,j)
    if j==4:
        assert all(c==0 for c in defect.v[:3]),'forced row n+4 failed'
    print('FULL SECTION',j,'terms',len(parts[j]),flush=True)
R6=invlap(forcing(parts,6))
F6=(ray(R6,0)+ray(R6,1)+shifts(parts,6,0)+shifts(parts,6,1))/n
ans=F6.v[0]
expr=S.factor(ans.as_expr())
print('COMPLETE F6=',expr,flush=True)
print('DEGREES=',ans.numer.degree(),ans.denom.degree(),flush=True)
print('DENOM=',S.factor(ans.denom.as_expr()),flush=True)
(out/'six_step_constant_exceptional.txt').write_text(str(expr)+'\n')
