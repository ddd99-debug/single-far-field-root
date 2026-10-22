"""Exact polynomial audit of written complete-source derivative identities.
Run with pharos compute DEFAULT only. This is evidence, not a proof.
"""
from pathlib import Path
import json
import sympy as s
src=Path(__file__).with_name('stage11b_round04_highcoeff_optimized.py').read_text()
exec(src.split('Vs=[{0:')[0])
data=json.loads(Path(__file__).with_name('stage11b_round04_highcoeff_optimized_d3.json').read_text())
loc={str(z):z for z in jets}
loc.update(sym)
ee={int(p):s.sympify(z,locals=loc) for p,z in data['coefficients'].items()}
B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2 \
  +tau*(a*dx(a)-e*dx(e))-a*e*tau*tau-dx(a)*dx(e) \
  -tau*(dx(a)*y+dx(e)*x)-3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y) \
  -tau*tau*x*y/2+u*u*(-2*a*e-a*x+e*y+v+x*y/2) \
  +u*(-2*dx(a*e)-dx(a)*x+dx(e)*y+dx(v))+v*tau*tau
Q=d1-d2+B
H6=a**6-15*a**4*e**2+15*a**2*e**4-e**6
H4=a**4-6*a*a*e*e+e**4
p6=H6/720
p5=s.Rational(7,360)*H6+I*H4/24-a*e*(a*a-e*e)*v/6
def A3(f): return tau*dx(f)+6*tau*u*f
check={str(j):str(s.factor((ee[j]-A3(p)).subs({dx(I):Q/tau-2*u*I})))
       for j,p in [(6,p6),(5,p5)]}
print(json.dumps(check),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps({'difference':check,'primitive6':str(p6),'primitive5':str(p5)},indent=2)+'\n')
assert all(z=='0' for z in check.values())
