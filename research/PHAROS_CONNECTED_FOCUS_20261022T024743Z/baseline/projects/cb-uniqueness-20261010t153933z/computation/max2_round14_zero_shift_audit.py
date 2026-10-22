"""Audit the derived full-cosine zero-shift coefficient; no seed/root search.

This consumes the preserved round13 symbolic background expression and
independently expands the right remainder of S_(p+3) H_p in a Laurent
Fourier variable. All outputs stay in computation/.
"""
import json
from pathlib import Path
import sympy as s

root = Path(__file__).resolve().parent
old = json.loads((root / 'max2_round13_actual_background.json').read_text())
p = s.symbols('p', positive=True, integer=True)
kap, t, a1, b, eps, r, ell = s.symbols('kap t a1 b eps r ell')
x = s.symbols('x', nonzero=True)
zeta = s.sqrt(3) / 2
loc = dict(p=p, kap=kap, t=t, a1=a1, b=b, sqrt=s.sqrt)

def lam(u):
    return -kap**2 * b * (u+1) * (u+2)

def ca(u, eta):
    return 2*u*(u+4)/(kap*eta*zeta*(u+3))

def ga(u, eta):
    return 4*ca(u, eta)/(u+1)

def aa(u):
    return 3*kap*u*(u+7)/(16*(u+1)*(u+2)*(u+3))

def ds(expr):
    return s.I*r*x*s.diff(expr, x)

g = eps*(x+x**-1)/2
nu = lam(p)/kap**2-s.Rational(1,4)
f, ss = s.symbols('f ss')
out = {}
den = s.prod(p+j for j in range(1,7))
for eta in (-1,1):
    cp, gp, gnext = ca(p,eta), ga(p,eta), ga(p+3,eta)
    h0 = f+cp*kap**2*ds(ds(g))-gp*(t+lam(p))*g
    h1 = 2*cp*kap**2*ds(g)
    b0 = ((ss-aa(p+3)*lam(p)-gnext*g)*h0
          -aa(p+3)*kap**2*(ds(ds(h0))+2*nu*ds(h1)))
    b1 = ((ss-aa(p+3)*lam(p)-gnext*g)*h1
          -aa(p+3)*kap**2*(2*ds(h0)+ds(ds(h1))))
    zero = s.expand(b0+s.I*ell*b1).coeff(x,0)
    quadratic = s.cancel(zero-(ss-aa(p+3)*lam(p))*f)
    claimed = (8*eps**2*p*(p+7)/(zeta**2*(p+6))
               *(r**2+4*t/(kap**2*(p+1))-4*b*(p+2)))
    difference = s.cancel(quadratic-claimed)
    assert difference == 0
    bg = s.sympify(old[str(eta)]['physical_reduced']['expression'], locals=loc)
    full = s.cancel(bg+claimed)
    rem = s.cancel(den*(full+6*a1**2*b*kap**2*p**3))
    rempoly = s.Poly(rem,p)
    assert rempoly.degree() <= 8
    a1zero = s.cancel(full.subs(a1,0))
    numerator, denominator = s.fraction(a1zero)
    n_poly, d_poly = s.Poly(numerator,p), s.Poly(denominator,p)
    quotient, remainder = s.div(n_poly,d_poly)
    out[str(eta)] = {
        'quadratic_difference': str(difference),
        'quadratic_full_expression': str(s.factor(claimed)),
        'remainder_denominator': str(s.expand(den)),
        'remainder_numerator_degree': rempoly.degree(),
        'remainder_coefficients_low_to_high': [str(s.factor(rempoly.nth(j))) for j in range(9)],
        'full_zero_shift_expression': str(s.factor(full)),
        'a1_zero_polynomial_part': str(s.factor(quotient.as_expr())),
    }
    print('eta',eta,'quadratic difference',difference,
          'remainder numerator degree',rempoly.degree(), flush=True)

# If an outward first-neighbor edge from ell=r vanishes, the next
# zero-frequency row cannot vanish: these are the two required k^2/kap^2.
prev = (p+1)*(b*(p+2)-s.Rational(3,4)*r**2)
nxt = (p+4)*(b*(p+5)-s.Rational(1,4)*r**2)
bridge = s.expand(nxt-prev)
assert s.expand(bridge-(6*b*(p+3)+(2*p-1)*r**2/4)) == 0
out['bridge_difference'] = str(s.factor(bridge))
(root / 'max2_round14_zero_shift_audit.json').write_text(json.dumps(out,indent=2))
print('bridge:',s.factor(bridge),flush=True)
