"""Non-certifying Decimal finite sections of the full REAL shape equation.

No packages, no model calls. Preserves exact Legendre multiplication coefficients.
The base is rescaled to U=phi_0+i*eps*phi_3*P_3; the new incident derivative
is the coefficient-one plane minus that base incidence. Its base-incidence
part cancels from f_inc exactly. Truncations do NOT establish range membership.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from pathlib import Path
import json, time

getcontext().prec=200
PI=D('3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651328230664709384460955058223172535940812848111745028410270193852110555964462294895493038196')
T=(-15+(160*PI*PI-375).sqrt())/4
A=-PI+(PI*PI+T).sqrt(); B=A+2*PI

def sincos(x):
    s=st=x; c=ct=D(1)
    for m in range(1,700):
        st *= -x*x/D((2*m)*(2*m+1)); ct *= -x*x/D((2*m-1)*(2*m))
        s+=st; c+=ct
        if abs(st)+abs(ct)<D('1e-205'): break
    return s,c

def jy(x, nmax):
    sx,cx=sincos(x)
    ys=[-cx/x, -cx/(x*x)-sx/x]
    for n in range(1,nmax): ys.append(D(2*n+1)*ys[-1]/x-ys[-2])
    js=[]; pref=D(1)
    for n in range(nmax+1):
        if n: pref*=x/D(2*n+1)
        term=total=D(1)
        for m in range(1,700):
            term*= -x*x/D(2*m*(2*n+2*m+1)); total+=term
            if abs(term)<D('1e-205'): break
        js.append(pref*total)
    return js,ys

def xmul(p):
    q={}
    for n,v in p.items():
        q[n+1]=q.get(n+1,F(0))+v*F(n+1,2*n+1)
        if n: q[n-1]=q.get(n-1,F(0))+v*F(n,2*n+1)
    return q

def zmul_column(n):
    xp=xmul({n:F(1)}); x3=xmul(xmul(xp)); ans={}
    for r in set(xp)|set(x3):
        v=F(5,2)*x3.get(r,0)-F(3,2)*xp.get(r,0)
        if v: ans[r]=D(v.numerator)/D(v.denominator)
    return ans

