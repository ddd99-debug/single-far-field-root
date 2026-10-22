"""Check the WRITTEN five-shift formulas and their common denominator.

This is a transcription audit against the independently expanded v2 row,
not a convergence computation. Run only via pharos compute DEFAULT.
"""
import json
from pathlib import Path
import sympy as s
root=Path(__file__).resolve().parent
raw=json.loads((root/'max2_round14_complete_cosine_row_v2.json').read_text())
p=s.symbols('p',positive=True,integer=True)
kap,t,a1,b,eps,r,ell=s.symbols('kap t a1 b eps r ell')
z=s.sqrt(3)/2
loc=dict(p=p,kap=kap,t=t,a1=a1,b=b,eps=eps,r=r,ell=ell,sqrt=s.sqrt)
P=lambda h:p+h
lam=lambda u:-kap**2*b*(u+1)*(u+2)
aa=lambda u:3*kap*u*(u+7)/(16*(u+1)*(u+2)*(u+3))
def ca(u,e):return 2*u*(u+4)/(kap*e*z*(u+3))
def ga(u,e):return 4*ca(u,e)/(u+1)
def ss(u,e):
    return (3*a1*u*(5*u*u+30*u+37)/(e*z*(u+3)*(u+1)*(u+2))
      -kap*u*(3*t+kap**2*((b-1)*u*u+(18*b-6)*u+29*b+7))
       /(8*(u+3)*(u+1)*(u+2)))
den=s.prod(P(h) for h in range(1,7))
out={}
for e in (-1,1):
    a2=e*a1-kap**3*z*b/8
    lp=lam(p); J=t+lp; nu=lp/kap**2-s.Rational(1,4)
    m20=-3*e*kap*p/(32*P(5)*P(7)*P(8))
    m11=-e*kap*p*(3*p+5)/(64*P(1)*P(2)*P(8))
    m02=e*kap*p/(16*P(1)*P(2))
    m10=e*kap*p*(kap**2*P(4)*P(11)-3*t)/(32*P(5)*P(7)*P(8))+z*p*P(4)*(2*a1+e*a2)/(2*P(5)*P(8))
    m01=(-e*kap**3*p*(p-2)*P(5)/(32*P(1)*P(2)*P(4))
      +e*kap*t*p*(p+27)/(64*P(1)*P(2)*P(8))
      +z*a1*p*(p-5)*P(5)/(6*P(1)*P(4))-e*z*a2*p*P(5)/(6*P(1)))
    m00=(z*p*t*a1*(p**4+19*p**3+69*p**2-181*p-904)/(6*P(1)*P(4)*P(5)*P(8))
      -e*z*p*t*a2*(p**3+15*p**2+90*p+188)/(6*P(1)*P(5)*P(8)))
    checks=[]
    for h in (-2,-1,0,1,2):
        old=sum(ell**u*s.sympify(raw[str(e)][str(h)][str(u)]['general']['expression'],locals=loc) for u in (0,1))
        if abs(h)==2:
            written=4*eps**2*p*P(7)/(z**2*P(6))*(r**2+4*t/(kap**2*P(1))-4*b*P(2)+h*r*ell)
        elif abs(h)==1:
            sh=h*r
            U=lp-kap**2*sh**2-2*kap**2*sh*ell
            W=lp**2-(6*lp*kap**2-kap**4)*sh**2+kap**4*sh**4+(-4*lp*kap**2*sh+4*kap**4*sh**3)*ell
            N=m20*W+(m11*lp+m10)*U+m02*lp**2+m01*lp+m00
            u=-ca(p,e)*kap**2*sh**2-ga(p,e)*J
            v=2*s.I*ca(p,e)*kap**2*sh
            S=(ss(p+3,e)-aa(p+3)*lp)*(u+s.I*ell*v)-aa(p+3)*kap**2*(-sh**2*u+2*s.I*nu*sh*v+s.I*ell*(2*s.I*sh*u-sh**2*v))-ga(p+3,e)*lp*ss(p,e)
            written=eps*(-8*P(7)*P(8)*N/(kap*z*P(6))+S)/2
        else:
            # The separate zero-shift audit already checked its complete formula.
            written=old
        diff=s.cancel(written-old)
        assert diff==0
        for u in (0,1):
            coeff=s.Poly(old,ell).nth(u)
            if h==0 and u==0:coeff+=6*a1**2*b*kap**2*p**3
            poly=s.Poly(s.cancel(den*coeff),p)
            assert poly.is_zero or poly.degree()<=8-u
            checks.append({'shift':h,'ell_power':u,'degree':None if poly.is_zero else poly.degree()})
        print('eta',e,'shift',h,'written difference',diff,flush=True)
    out[str(e)]=checks
(root/'max2_round14_written_row_check.json').write_text(json.dumps(out,indent=2))
