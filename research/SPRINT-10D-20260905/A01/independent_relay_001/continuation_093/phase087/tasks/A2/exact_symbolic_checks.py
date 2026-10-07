"""Exact algebra checks only; no scattering discretization or numerical search."""
import sympy as s

b, delta, k, theta = s.symbols('b delta k theta', positive=True, real=True)
r = s.sqrt(delta**2 + 4*b**2*s.sin(theta)**2)
actual = s.diff(2*b*s.exp(s.I*k*r)/r, b)
claimed = s.exp(s.I*k*r)*(2*delta**2/r**3 + 2*s.I*k*(1-delta**2/r**2))
assert s.simplify(actual-claimed) == 0
print('PASS exact b derivative of the full theta-integrand')

rho, rho_p = s.symbols('rho rho_p', positive=True, real=True)
pref = s.sqrt(rho_p/rho)
assert s.simplify(s.diff(pref,rho_p) - pref/(2*rho_p)) == 0
assert s.simplify(s.diff(pref,rho_p) - pref/rho_p + pref/(2*rho_p)) == 0
print('PASS source-area derivative in the averaged double layer')

R, beta = s.symbols('R beta', real=True)
u, v, x, z = s.symbols('u v x z', real=True)
distance_squared = (R*s.sin(beta)+u-x)**2 + (-R*s.cos(beta)+v-z)**2
linear = s.sin(beta)*(u-x)-s.cos(beta)*(v-z)
assert s.trigsimp(s.expand(distance_squared - R**2 - 2*R*linear - (u-x)**2 - (v-z)**2)) == 0
print('PASS local distance linear term has + omega dot x')

alpha, gamma = s.symbols('alpha gamma', real=True)
m, N = s.symbols('m N', positive=True, real=True)
phasors = m*N*(s.exp(s.I*alpha)+s.exp(-s.I*alpha)+s.exp(s.I*(s.pi/2+gamma))+s.exp(s.I*(s.pi/2-gamma)))
target = 2*m*N*s.cos(alpha)+2*s.I*m*N*s.cos(gamma)
assert s.simplify(s.expand_complex(phasors-target)) == 0
print('PASS complete four-phasor coefficient identity')

print('ALL 4 EXACT SYMBOLIC CHECKS PASSED; no numerical scattering or optimizer used')
