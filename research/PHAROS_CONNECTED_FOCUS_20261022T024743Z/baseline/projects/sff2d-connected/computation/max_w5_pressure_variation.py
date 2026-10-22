"""Exploratory GO first-variation test, not a physical-source certificate.

Run only with: pharos compute computation/max_w5_pressure_variation.py
The exact expression tested is derived in max's continuation notes.
"""
from pathlib import Path
import json
import sympy as sp
import numpy as np
from scipy.integrate import quad

c = sp.symbols('c', real=True)
h = 1 + sp.Rational(89,24)*c**4 - sp.Rational(81,40)*c**6
f = sp.expand(h + (1-c*c)*sp.diff(h,c,2) - c*sp.diff(h,c))
aa = sp.symbols('a0:5')
P = sum(aa[j]*c**(2*j) for j in range(5))
sol = sp.solve(sp.Poly(c*P-(1-c*c)*sp.diff(P,c)+c**3*f,c).coeffs(),aa)
P = sp.factor(P.subs(sol))
Ay = sp.integrate(-c*c*f,(c,0,c))
Att = sp.factor((1-c*c)*P+c*Ay)
off_without_s = sp.factor((-c*c*sp.diff(h,c)-Ay+c*P)/2)
det = sp.factor(-c*c*h*Att-(1-c*c)*off_without_s**2)
result = {
    'h': str(h), 'f': str(sp.factor(f)), 'Ax_over_s': str(P),
    'Ay': str(sp.factor(Ay)), 'At': str(Att),
    'off_over_s': str(off_without_s), 'det': str(det),
    'det_samples': {str(x): str(det.subs(c,sp.Rational(x))) for x in ['1/4','1/2','3/4','1']},
}

hf = sp.lambdify(c,h,'numpy')
hcf = sp.lambdify(c,sp.diff(h,c),'numpy')
ff = sp.lambdify(c,f,'numpy')

def pressure_variation(p,q):
    # Scale away a harmless positive exponential to avoid overflow.
    shift = abs(p)+abs(q)
    def integrand(theta):
        cc,ss=np.cos(theta),np.sin(theta)
        hh=hf(cc)
        hp=-ss*hcf(cc)
        xx=-cc*hh+ss*hp
        yy=ss*hh+cc*hp
        rr=-p*cc+q*ss
        return np.exp(rr-shift)*cc*cc*rr*(ff(cc)+p*xx+q*yy)
    val,err=quad(integrand,-np.pi/2,np.pi/2,epsabs=1e-13,epsrel=1e-10,limit=250)
    return val,err,shift

grid=[]
for p in [-20,-8,-2,-.1,0,.1,1,2,4,8,12,20,40,80]:
    for q in [0,.1,.5,1,2,3,4,6,8,12,20]:
        if p==q==0:
            continue
        val,err,shift=pressure_variation(p,q)
        if val < -10*err:
            grid.append({'p':p,'q':q,'scaled_value':val,'quad_error_estimate':err,'shift':shift})
result['negative_samples'] = grid
result['scope'] = 'First variation of a geometric-optics scalar pressure only; floating values are not certificates.'
out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
