"""Exact check of the two local Weyl coefficients needed by A02.

Question fixed before computation: do the independently derived Riccati
and half-density expressions give the printed b1, b2, E coefficients?
This is a symbolic identity check, not a test of an obstacle or a search.
Run only through pharos compute, default tier.
"""
import sympy as s

z, S, B, C, kap, kapp, k2 = s.symbols('z S B C kap kapp k2', real=True)
p = 1 + z*z
t = C + 2*B*z + S*z*z
v = B*B + C*C + 2*B*(S+C)*z + (S*S+B*B)*z*z
K = S*C-B*B
Vg = kap*kap/4+K/2
moyal = (C*C*z*z+(B*C+2*kapp)*z**3-(2*kap*kap+K)*z**4)/(4*p*p)
numerator = k2+Vg+(S-C)**2/4+B*B-3*v/(2*p)+5*t*t/(4*p*p)+moyal
b = numerator/(2*s.sqrt(p))
actual = [s.simplify(s.diff(b,z,j).subs(z,0)/s.factorial(j)) for j in range(3)]
expected = [
    (k2+(kap*kap+S*S)/4-B*B)/2,
    B*(C-3*S/2),
    -k2/4-kap*kap/16-13*S*S/16-3*C*C/8+5*S*C/4+11*B*B/4,
]
for j,(a,e) in enumerate(zip(actual,expected)):
    difference=s.simplify(a-e)
    print('b'+str(j)+' =',s.factor(a))
    print('difference =',difference)
    assert difference == 0
rho=-3*kap*kap-K-C*C/2
E=s.simplify(actual[2]+rho/4)
print('E =',s.factor(E))
assert s.simplify(E-(-k2/4-13*(kap*kap+S*S)/16-C*C/2+S*C+3*B*B)) == 0
print('Metric check: E_cov=1-2*kap*t+(kap**2-K)*t**2; F_cov=B*C*t**2/2; G_cov=1+C**2*t**2')
print('log(mu)_tt=-kap**2-K+C**2; Vg=kap**2/4+K/2')
print('ALL THREE FINITE SYMBOL IDENTITIES PASS')
