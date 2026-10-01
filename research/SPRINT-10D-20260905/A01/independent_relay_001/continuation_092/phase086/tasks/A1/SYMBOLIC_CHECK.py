"""Exact algebra checks for C092 A1. No numerical scattering, modes or model calls."""
from fractions import Fraction
from pathlib import Path
import json
import sympy as s

u,K,k,t=s.symbols('u K k t', real=True, positive=True)
W0,W2,r1,r2,Et=s.symbols('W0 W2 r1 r2 Et',real=True)
# Exact constant-weight latitude integral (algebra test only; not a physical far field).
I=s.integrate(u*(2-u)*s.cos(K*u),(u,0,2))
formula=(-2*s.cos(2*K)-2)/K**2+2*s.sin(2*K)/K**3
assert s.simplify(I-formula)==0
# General integration-by-parts formula checked on an arbitrary polynomial weight.
c=s.symbols('c0:7',real=True)
W=sum(c[j]*u**j for j in range(len(c)))
A=u*W
V=u*(2-u)*W/2
long_left=k*s.integrate(A*s.sin(k*t*u),(u,0,2))
long_right=-2*W.subs(u,2)*s.cos(2*k*t)/t+(s.diff(A,u).subs(u,2)*s.sin(2*k*t)-s.integrate(s.diff(A,u,2)*s.sin(k*t*u),(u,0,2)))/(k*t**2)
assert s.simplify(long_left-long_right)==0
trans_left=k**2*s.integrate(V*s.cos(k*t*u),(u,0,2))
trans_right=-(W.subs(u,2)*s.cos(2*k*t)+W.subs(u,0))/t**2+(-s.diff(V,u,2).subs(u,2)*s.sin(2*k*t)+s.integrate(s.diff(V,u,3)*s.sin(k*t*u),(u,0,2)))/(k*t**3)
assert s.simplify(trans_left-trans_right)==0
# Elimination uses no inverse of W2.
back=(r1-Et)*t/2
left=-(back+W0)/t**2+r2
right=Et/(2*t)-W0/t**2-r1/(2*t)+r2
assert s.simplify(left-right)==0
# Pole angular normalization: integral cos²=pi; u(2-u)' endpoint=+/-2.
phi=s.symbols('phi',real=True)
assert s.integrate(s.cos(phi)**2,(phi,0,2*s.pi))==s.pi
assert s.diff(u*(2-u),u).subs(u,0)==2
assert s.diff(u*(2-u),u).subs(u,2)==-2
out={"status":"PASS_EXACT_ALGEBRA_ONLY","checks":["constant-weight integral sign and coefficient","general degree-six polynomial longitudinal integration by parts","general degree-six polynomial transverse integration by parts","backward coefficient elimination without division","endpoint angular normalization"],"scattering_solve":False,"floating_point_certificate":False,"physical_constant_weight_claim":False}
print(json.dumps(out,indent=2))
