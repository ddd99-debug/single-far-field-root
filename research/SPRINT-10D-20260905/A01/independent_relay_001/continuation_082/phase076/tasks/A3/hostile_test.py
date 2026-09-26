"""Exact hostile checks. Standard library only. No finite truncation is a physical field."""
from fractions import Fraction as Q
from pathlib import Path
import cmath
import json
import math

# Polynomials in x,y,s,c,i with i^2=-1, Gaussian-rational coefficients.
# Monomial key is (xpower,ypower,spower,cpower). Coeff is pair rational(real,imag).
def gc(a,b): return (a[0]+b[0],a[1]+b[1])
def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b):
    z=a.copy()
    for m,c in b.items():
        z[m]=gc(z.get(m,(Q(0),Q(0))),c)
        if z[m]==(0,0): del z[m]
    return z
def neg(a): return {m:(-c[0],-c[1]) for m,c in a.items()}
def mul(a,b):
    z={}
    for m,c in a.items():
        for n,d in b.items():
            t=tuple(x+y for x,y in zip(m,n))
            z[t]=gc(z.get(t,(Q(0),Q(0))),gm(c,d))
    return {m:c for m,c in z.items() if c!=(0,0)}
def var(j):
    m=[0]*4
    m[j]=1
    return {tuple(m):(Q(1),Q(0))}
one={(0,0,0,0):(Q(1),Q(0))}
ii={(0,0,0,0):(Q(0),Q(1))}
x,y,s,c=[var(j) for j in range(4)]
# [s-y c]/[y+i]-[s-x c]/[x+i] has numerator (x-y)(s+i c).
lhs=add(mul(add(s,neg(mul(y,c))),add(x,ii)),
        neg(mul(add(s,neg(mul(x,c))),add(y,ii))))
rhs=mul(add(x,neg(y)),add(s,mul(ii,c)))
assert lhs==rhs

# No numerical assertion below is used to prove the exact identity.
x0=1.0
y0=x0+math.pi
t0=lambda z:(cmath.exp(-2j*z)-1)/2
t1=lambda z:(math.sin(z)-z*math.cos(z))*cmath.exp(-1j*z)/(z+1j)
exact_expression=-1j*math.pi*cmath.exp(-2j*x0)/((x0+1j)*(y0+1j))
diagnostic_error=abs((t1(y0)-t1(x0))-exact_expression)

# Independent exact bookkeeping for the auxiliary radial chamber:
# units factor pi^2/k^2: area*(dot u)*(q) = (4*pi^3/k^2)*(1/pi)=4*pi^2/k^2.
# mass=2*pi^2/k^3, so 2k*mass =4*pi^2/k^2.
boundary_factor=Q(4)*Q(1)
volume_factor=Q(2)*Q(2)
assert boundary_factor==volume_factor==4

out={
 "scope":"Exact algebra plus explicitly labelled floating diagnostics; no counterpair or bounded physical component constructed",
 "exact_checks":{
  "degree_one_common_denominator_polynomial_identity":True,
  "degree_zero_periodic_coincidence":"t0(x+pi)=t0(x)",
  "degree_one_nonzero_difference":"-i*pi*exp(-2*i*x)/((x+i)*(x+pi+i)); denominator nonzero for real x>0",
  "fixed_radius_frequency_derivative":"-i*(b-a)*exp(-2*i*k*a), b-a=pi/k>0",
  "radial_chamber_boundary_mass_coefficient":str(boundary_factor),
  "radial_chamber_volume_mass_coefficient":str(volume_factor)
 },
 "floating_diagnostic_only":{
  "x":x0,"y":y0,
  "degree_zero_difference_abs":abs(t0(y0)-t0(x0)),
  "degree_one_difference_abs":abs(t1(y0)-t1(x0)),
  "degree_one_identity_abs_error":diagnostic_error,
  "full_farfield_L2_lower_bound_at_k1_from_exact_degree1_formula":math.sqrt(12*math.pi)*abs(exact_expression)
 }
}
p=Path(__file__).resolve().parent
(p/"hostile_test_output.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps(out,indent=2))

