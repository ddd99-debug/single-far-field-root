"""First-run mathematical body preserved from the tool call, with this new header.

SUPERSEDED: Vg below has the wrong intrinsic-curvature sign. Its arithmetic
check passed because the expected formula used the same mistaken input.
This preserved version is not to be used as mathematical evidence for the
current corrected coefficient. The current script and written metric
derivation correct Vg to kap**2/4+K/2.
"""
import sympy as s

z, S, B, C, kap, kapp, k2 = s.symbols('z S B C kap kapp k2', real=True)
p = 1 + z*z
t = C + 2*B*z + S*z*z
v = B*B + C*C + 2*B*(S+C)*z + (S*S+B*B)*z*z
K = S*C-B*B
Vg = kap*kap/4-K/2
moyal = (C*C*z*z+(B*C+2*kapp)*z**3-(2*kap*kap+K)*z**4)/(4*p*p)
numerator = k2+Vg+(S-C)**2/4+B*B-3*v/(2*p)+5*t*t/(4*p*p)+moyal
b = numerator/(2*s.sqrt(p))
actual = [s.simplify(s.diff(b,z,j).subs(z,0)/s.factorial(j)) for j in range(3)]
expected = [
    (k2+(kap*kap+S*S)/4-S*C)/2,
    B*(C-3*S/2),
    -k2/4-kap*kap/16-13*S*S/16-3*C*C/8+3*S*C/2+5*B*B/2,
]
for j,(a,e) in enumerate(zip(actual,expected)):
    difference=s.simplify(a-e)
    print('b'+str(j)+' =',s.factor(a))
    print('difference =',difference)
    assert difference == 0
rho=-3*kap*kap-K-C*C/2
E=s.simplify(actual[2]+rho/4)
print('E =',s.factor(E))
assert s.simplify(E-(-k2/4-13*(kap*kap+S*S)/16-C*C/2+5*S*C/4+11*B*B/4)) == 0
print('ALL THREE FINITE SYMBOL IDENTITIES PASS')
