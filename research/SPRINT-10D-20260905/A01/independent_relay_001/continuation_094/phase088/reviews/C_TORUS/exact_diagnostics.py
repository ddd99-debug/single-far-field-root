"""Exact structural diagnostics for frozen Module III; no scattering search.

All arithmetic is rational (including Gaussian rationals). These finite tests
check identities, not asymptotic inequalities or the upstream continuation.
"""
from fractions import Fraction as F
from math import isqrt
import json

def qs(x):
    x=F(x); a=isqrt(x.numerator); b=isqrt(x.denominator)
    assert a*a==x.numerator and b*b==x.denominator
    return F(a,b)

class Dual:
    def __init__(self,x,d=0): self.x,self.d=F(x),F(d)
    def __add__(a,b):
        if not isinstance(b,Dual): b=Dual(b)
        return Dual(a.x+b.x,a.d+b.d)
    __radd__=__add__
    def __neg__(a): return Dual(-a.x,-a.d)
    def __sub__(a,b): return a+-b if isinstance(b,Dual) else a+Dual(-b)
    def __rsub__(a,b): return -a+b
    def __mul__(a,b):
        if not isinstance(b,Dual): b=Dual(b)
        return Dual(a.x*b.x,a.d*b.x+a.x*b.d)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,Dual): b=Dual(b)
        return Dual(a.x/b.x,(a.d*b.x-a.x*b.d)/(b.x*b.x))
    def sqrt(a):
        r=qs(a.x); return Dual(r,a.d/(2*r))

def cmul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cadd(a,b): return (a[0]+b[0],a[1]+b[1])
def cdiv(a,b):
    den=b[0]*b[0]+b[1]*b[1]
    return cmul(a,(b[0]/den,-b[1]/den))
def cpow_i(n): return [(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))][n%4]

counts={}
counts['theta_derivative_exact']=0
for delta,t,hyp in [(3,4,5),(5,12,13),(8,15,17),(7,24,25)]:
    for bv in [F(t),F(3*t,2),F(7*t,3)]:
        b=Dual(bv,1); sn=F(t)/(2*bv)
        rr=(Dual(delta*delta)+4*b*b*sn*sn).sqrt()
        amplitude=2*b/rr
        assert rr.x==hyp
        assert amplitude.d==2*F(delta*delta)/rr.x**3
        for k in [F(1,7),F(1),F(13,2)]:
            assert amplitude.x*k*rr.d==2*k*(1-F(delta*delta)/rr.x**2)
            counts['theta_derivative_exact']+=1

counts['area_normal_exact']=0
for m in range(1,9):
    for n in range(1,9):
        for nu in [F(-1),F(-3,5),F(0),F(5,13),F(1)]:
            rho=Dual(m*m); source=Dual(n*n,nu)
            b=(rho*source).sqrt(); pref=source/b
            assert b.d==b.x*nu/(2*source.x)
            assert pref.d==pref.x*nu/(2*source.x)
            # Derivative of area-weighted integral minus derivative of area.
            assert pref.d-nu*pref.x/source.x==-nu*pref.x/(2*source.x)
            counts['area_normal_exact']+=1

def circle(a,t):
    return (a*(1-t*t)/(1+t*t),a*2*t/(1+t*t))
counts['circle_contact_exact']=0
for a in [F(1,100),F(1,3),F(7,2)]:
    for t in [F(-2),F(-1,2),F(0),F(1,3),F(3)]:
        for sp in [F(-3),F(-1,3),F(1,2),F(2)]:
            x=circle(a,t); y=circle(a,sp)
            delta2=sum((y[i]-x[i])**2 for i in [0,1])
            normal_dot=sum((y[i]-x[i])*y[i]/a for i in [0,1])
            assert normal_dot==delta2/(2*a)
            counts['circle_contact_exact']+=1

counts['wronskian_load_exact']=0
for j in [F(1,3),F(2),F(-3,7)]:
    for y in [F(-2),F(4,5)]:
        for jp in [F(0),F(3,2)]:
            for w in [F(1,7),F(5)]:
                yp=(w+jp*y)/j
                H=(j,y); Hp=(jp,yp)
                lhs=cadd((jp,F(0)),tuple(-q for q in cdiv(cmul((j,F(0)),Hp),H)))
                rhs=cdiv((F(0),-w),H)
                assert lhs==rhs
                counts['wronskian_load_exact']+=1

counts['fourier_phase_exact']=0
for n in range(-100,101):
    assert cmul(cpow_i(n),cpow_i(-n))==(F(1),F(0))
    counts['fourier_phase_exact']+=1

counts['four_phasor_exact']=0
for ca,sa in [(F(3,5),F(4,5)),(F(-5,13),F(12,13)),(F(0),F(1))]:
    for cg,sg in [(F(5,13),F(12,13)),(F(-3,5),F(4,5)),(F(0),F(1))]:
        assert ca*ca+sa*sa==1 and cg*cg+sg*sg==1
        phases=[(ca,sa),(ca,-sa),(-sg,cg),(sg,cg)]
        total=(sum(p[0] for p in phases),sum(p[1] for p in phases))
        assert total==(2*ca,2*cg)
        counts['four_phasor_exact']+=1

# The local concentration model has exact primitive 2 theta/sqrt(delta^2+4 b^2 theta^2).
# Dual differentiation checks it without quadrature. Its upper-end value tends
# to 1/b for every fixed positive endpoint as delta decreases to zero.
counts['concentration_primitive_exact']=0
for dv,tv,hyp in [(3,4,5),(5,12,13),(8,15,17)]:
    for b in [F(1),F(7,3),F(11)]:
        theta=Dual(F(tv)/(2*b),1)
        rr=(Dual(dv*dv)+4*b*b*theta*theta).sqrt()
        primitive=2*theta/rr
        assert primitive.d==2*F(dv*dv)/rr.x**3
        counts['concentration_primitive_exact']+=1

print(json.dumps({'arithmetic':'exact fractions; no floating-point arithmetic',
 'scope':'structural identities only; no asymptotic or original-theorem certificate',
 'checks':counts,'all_assertions_passed':True},indent=2))
