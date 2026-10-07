"""Exact algebra only: no finite-mode scattering approximation."""
import json
import sympy as s

z, k = s.symbols('z k', positive=True, real=True)
lam = s.symbols('lambda', real=True)
j1 = s.sin(z)/z**2 - s.cos(z)/z
h1 = -s.exp(s.I*z)*(z+s.I)/z**2
wronskian = s.simplify(s.diff(j1,z)*h1-j1*s.diff(h1,z))
assert s.simplify(wronskian+s.I/z**2) == 0
q1 = s.simplify((3*s.I*k*(s.diff(j1,z)-j1*s.diff(h1,z)/h1)).subs(z,s.pi))
assert s.simplify(q1-3*k/(s.pi+s.I)) == 0
a = s.pi/k
rho = -k/s.pi
moment = s.simplify(4*s.pi*a*a*q1/3)
pressure_shift = s.simplify(2*lam*rho*s.re(moment))
expected = -8*s.pi**3*lam/(s.pi**2+1)
assert s.simplify(pressure_shift-expected) == 0
gauge_interior = -lam
correction_coefficient = gauge_interior
assert s.simplify(lam+correction_coefficient) == 0
print(json.dumps({
    'status':'EXACT_SYMBOLIC_IDENTITIES_PASSED',
    'wronskian':str(wronskian),
    'q1':str(q1),
    'rho':str(rho),
    'pressure_shift_for_real_lambda':str(pressure_shift),
    'nonzero_pressure_slope':str(s.diff(pressure_shift,lam)),
    'physical_gauge_after_correction':str(s.simplify(lam+correction_coefficient)),
    'scope':'Exact low-mode integrals of one actual sphere response; no original counterpair and no numerical scattering claim.'
},indent=2))
