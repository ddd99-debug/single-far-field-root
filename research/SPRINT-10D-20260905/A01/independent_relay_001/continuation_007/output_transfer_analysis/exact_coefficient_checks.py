"""Exact rational/algebraic checks for EXACT_OUTPUT_TRANSFER.md.

These checks do not replace the all-index estimates or verify actual N.
No floating-point Bessel evaluations or finite truncation conclusions.
"""
import json
from pathlib import Path
import sympy as s

t = s.symbols('t', real=True)
projection = []
for n in range(9):
    cn = s.diff(s.legendre(n + 1, t), t)
    leading = s.Poly(cn, t).LC()
    norm = s.Rational(2 * (n + 1) * (n + 2), 2 * n + 3)
    assert leading == 2**n * s.rf(s.Rational(3, 2), n) / s.factorial(n)
    for r in range(6):
        observed = s.integrate((1-t*t) * t**(n+2*r) * cn, (t, -1, 1)) / norm
        claimed = s.factorial(n+2*r) / (
            leading * s.factorial(n) * 4**r * s.factorial(r)
            * s.rf(n+s.Rational(5, 2), r))
        assert s.cancel(observed - claimed) == 0
        projection.append({'n': n, 'r': r, 'coefficient': str(observed)})

D,z,x = s.symbols('D z xi', nonzero=True)
A = (D-z*z)/4
B = (D-z*z)**2/32 + (5*z*z-D)/8
c1_raw = A/(z*x) + z*x/4
c2_raw = (A+B)/(z*z*x*x) - s.Rational(3,8) + z*z*x*x/32 + A/4
c1 = (D-z*z*(1-x*x))/(4*z*x)
c2 = c1*c1/2 + (D+3*z*z*(1-x*x))/(8*z*z*x*x)
assert s.cancel(c1_raw-c1) == 0
assert s.cancel(c2_raw-c2) == 0
b = s.symbols('b', positive=True)
special_c1 = s.factor(c1.subs({D:b*b*(1-x*x), z:b}))
special_c2 = s.factor(c2.subs({D:b*b*(1-x*x), z:b}))
assert special_c1 == 0
assert s.cancel(special_c2 - (1-x*x)/(2*x*x)) == 0

q,aa,bb = s.symbols('q aa bb')
ya = 1 + aa*q/4 + (aa*aa/32-aa/8)*q*q
yb = 1 + bb*q/4 + (bb*bb/32-bb/8)*q*q
radial = s.series(yb/ya, q, 0, 3).removeO().expand()
radial_claim = 1+(bb-aa)*q/4+((bb-aa)**2/32-(bb-aa)/8)*q*q
assert s.expand(radial-radial_claim) == 0

polynomials = []
for n in range(2,13):
    cn = s.Poly(s.diff(s.legendre(n+1,t),t),t)
    observed = -cn.coeff_monomial(t**(n-2))/cn.LC()
    claimed = s.Rational(n*(n-1),1)/(4*(n+s.Rational(1,2)))
    assert observed == claimed
    if n>=4:
        observed2=cn.coeff_monomial(t**(n-4))/cn.LC()
        claimed2=s.Rational(n*(n-1)*(n-2)*(n-3),1)/(
            32*(n+s.Rational(1,2))*(n-s.Rational(1,2)))
        assert observed2 == claimed2
    polynomials.append({'n':n,'first_lower_positive_ratio':str(observed)})

result = {
    'arithmetic':'SymPy exact integers and rationals; no floating-point arithmetic',
    'sympy_version':s.__version__,
    'projection_checks':projection,
    'angular_checks':polynomials,
    'radial_ratio_expansion':str(s.factor(radial_claim)),
    'c1':str(c1),
    'c2':str(c2),
    'z_equals_b_c1':str(special_c1),
    'z_equals_b_c2':str(special_c2),
    'all_assertions_satisfied':True,
    'scope':'Exact finite algebra checks only. Whole-tail and limiting claims are proved in the companion text. No actual-N noncancellation test.'
}
out=Path(__file__).with_name('exact_coefficient_checks.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_assertions_satisfied':True,
    'projection_count':len(projection),'angular_count':len(polynomials),
    'z_equals_b_c2':str(special_c2),'output':str(out)},indent=2))
