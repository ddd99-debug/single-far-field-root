"""Independent exact algebra only; no numerical scattering or theorem oracle."""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as s

checks = {}
def check(name, condition):
    checks[name] = bool(condition)
    assert checks[name], name

r = F(25, 28)
C1 = r**3 / 3
C2 = r**5 / 3 + F(8, 27)*r**3
D1 = F(31, 140)*(F(12, 5)*C1 + F(4, 5)*C2)
eps = F(550, 273)*D1
check("D0_lower", F(151, 100)**2 < F(1691, 735))
check("D0_cosh_substitution", F(7, 3)-F(8, 5)*(F(50, 49)-1) == F(1691, 735))
check("Rstrip_upper", F(200, 251) < r*r)
check("rstar_lower", (2*F(39, 50)**2+1)**2 < 5)
check("exp_one_fifth_remainder", F(1, 5) + F(1, 50)/(1-F(1, 15)) == F(31, 140))
check("chord_constant", D1 == F(640634375, 3252759552))
check("chord_relative_error", eps == F(176174453125, 444001678848) and eps < F(2, 5))
check("chord_positive_margin", 1-2*eps-eps*eps > F(1, 25))
check("b0_rational_upper", F(25, 28)*F(20, 21) == F(125, 147))
check("improvement_over_old", (1+F(125, 147)**2)**2 < 3)
check("b0_lower_vs_rc", F(3, 4)*F(19, 20)**2 > F(1, 2))
check("rho_new_below_one", F(1, 2) < F(125, 147)**2)

A, b, a, u, v, w, z = s.symbols("A b a u v w z", real=True)
R = s.sqrt(2/(1+s.sqrt(1+4*A)))
D = s.sqrt(1+4*A)
check("radial_first_derivative", s.simplify(s.diff(R,A)+R**3/(2*D)) == 0)
check("radial_second_derivative", s.simplify(s.diff(R,A,2)-(3*R**5/(4*D**2)+R**3/D**3)) == 0)
Ppath = 2*(a**4-6*a*a*b*b+b**4)+2*(a*a-b*b)-1
Fuv = -u**4/s.Integer(2)+3*u*u*v*v-v**4/s.Integer(2)+2*u*v-1
check("quartic_path_expansion", s.expand((a+s.I*b)**4+(a-s.I*b)**4+(a+s.I*b)**2+(a-s.I*b)**2-1-Ppath) == 0)
check("uv_substitution", s.expand(Ppath.subs({a:(u+v)/2,b:(u-v)/2})-Fuv) == 0)
check("discriminant_lower", s.expand(32*b**4-8*b*b+3-(32*(b*b-s.Rational(1,8))**2+s.Rational(5,2))) == 0)
check("a_greater_b_certificate", s.expand(32*b**4-8*b*b+3-(1-4*b*b)**2-(16*b**4+2)) == 0)
G = 2*z**3-15*z*z+24*z+1
stationary = Fuv.subs(u,w*v).expand().subs(v**4,1/(w*w*(w*w-3)**2)).subs(v*v,1/(w*(w*w-3)))
check("stationary_polynomial", s.factor(stationary*2*w*w*(w*w-3)**2+G.subs(z,w*w)) == 0)
check("G_derivative", s.expand(s.diff(G,z)-6*(z-1)*(z-4)) == 0)
check("G_endpoint_values", [G.subs(z,x) for x in (3,4,5,s.Rational(129,25))] == [-8,-15,-4,s.Rational(3628,15625)])
f = 8*b**4+s.Rational(36,5)*b**3-s.Rational(2529,1000)*b+s.Rational(41039,80000)
positive = (b-s.Rational(23,80))**2*(8*b*b+s.Rational(59,5)*b+s.Rational(4899,800))+s.Rational(269,16000)*b+s.Rational(1397,204800)
check("cstar_positive_certificate", s.expand(f-positive) == 0)
check("cstar_polynomial_sign", s.expand(Ppath.subs(a,b+s.Rational(9,20))+f) == 0)
for n in range(1,5):
    for j in range(-n,n+1):
        total = sum((-1)**(h+1)/(4*n*s.sin(s.pi*(2*h-1)/(4*n))**2)*s.exp(s.I*j*s.pi*(2*h-1)/(2*n)) for h in range(1,2*n+1))
        difference = s.simplify(s.expand_complex(total)-s.I*j)
        check(f"Bernstein_identity_n{n}_j{j}", s.simplify(s.together(difference)) == 0)

payload = {"scope":"Exact rational and symbolic identities only; analytic proof checked separately.","checks":checks,"D1_upper":str(D1),"epsilon_upper":str(eps)}
out = Path(__file__).with_name("independent_exact_checks.json")
out.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
print(json.dumps(payload,indent=2))
