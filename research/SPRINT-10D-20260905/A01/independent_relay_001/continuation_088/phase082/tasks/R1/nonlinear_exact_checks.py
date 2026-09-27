"""Exact algebra supporting D/E; no floating-point PDE or theorem certificate."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

def d(l):
    ans = 1
    for j in range(1, l + 1):
        ans *= 2 * j - 1
    return ans

def mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])

def add(z, w):
    return (z[0]+w[0], z[1]+w[1])

def neg(z):
    return (-z[0], -z[1])

def conj(z):
    return (z[0], -z[1])

def norm2(z):
    return z[0]*z[0]+z[1]*z[1]

def scale(z, c):
    return (z[0]*c, z[1]*c)

def div(z, w):
    return scale(mul(z, conj(w)), 1/norm2(w))

lines = ["Exact rational/integer checks, not a numerical PDE certificate."]
count = 0
for l in range(31):
    c = Q(1)
    for j in range(l + 1):
        formula = Q(factorial(l+j)*factorial(2*j), factorial(l-j)*factorial(j)**2*2**(2*j))
        assert c == formula and c > 0
        if j < l:
            c *= Q((2*j+1)*(l-j)*(l+j+1), 2*(j+1))
        count += 1
    assert c == d(l)**2
lines.append(f"PASS: {count} positive Hankel coefficients, recurrence and final D_l^2, l=0..30.")

for n in range(1, 31):
    ja, ya, jb, yb = Q(n, 3), Q(-2*n-1, 5), Q(n+2, 7), Q(-n-4, 11)
    ha, hb = (ja, ya), (jb, yb)
    delta = ja*yb-jb*ya
    assert delta != 0
    qa, qb = Q(n+1, 2), Q(n+3, 4)
    C = (Q(n-7, 13), Q(2*n-9, 17))
    xa, xb = Q(n-5, 19), Q(3*n+1, 23)
    ta = div(add(scale(C, -ja), (-qa*xa, Q(0))), ha)
    tb = div(add(scale(C, -jb), (-qb*xb, Q(0))), hb)
    zeta = add(ta, neg(tb))
    lhs = mul(hb, zeta)[1]
    rhs = -delta/norm2(ha)*(mul(C, conj(ha))[0]+qa*xa)
    assert lhs == rhs
    u, v = div((-qa, Q(0)), ha), div((qb, Q(0)), hb)
    det = mul(conj(u), v)[1]
    assert det == qa*qb*delta/(norm2(ha)*norm2(hb))
    inverse_row_norm_squared = norm2(v)/(det*det)
    assert inverse_row_norm_squared == norm2(ha)**2*norm2(hb)/(qa*qa*delta*delta)
    xa_star = -mul(C, conj(ha))[0]/qa
    xb_star = -mul(C, conj(hb))[0]/qb
    target = mul(C, add(div((ja,Q(0)), ha), neg(div((jb,Q(0)), hb))))
    assert add(scale(u, xa_star), scale(v, xb_star)) == target
lines.append("PASS: 30 exact unequal-outgoing identities, determinant signs, inverse-row norms, and actual-target real controls.")

for gamma in (Q(7,10), Q(3,4), Q(4,5), Q(1)):
    exponents = (gamma-Q(2,3), 2*gamma-Q(4,3), gamma-Q(1,3))
    assert min(exponents) > 0
    lines.append(f"PASS: strong gamma={gamma}, normalized exponents={','.join(map(str,exponents))}.")
for gamma in (Q(4,5), Q(1)):
    assert min(gamma-Q(3,4), 2*gamma-Q(3,2), gamma-Q(1,2)) > 0
assert Q(3,4)-Q(1,24) == Q(17,24) > Q(2,3)
t = Q(1,4)
assert (1-t, 1+2*t, 2-2*t, 2-t) == (Q(3,4), Q(3,2), Q(3,2), Q(7,4))
lines.append("PASS: one-step control/tail/quadratic/mixed exponents 3/4,3/2,3/2,7/4; 17/24>2/3.")

for l in range(1,31):
    assert d(l+2) == (2*l+1)*(2*l+3)*d(l)
    assert d(l+1) == (2*l+1)*d(l)
    # Exact ratio of K^(2l)/((2l+1)D_l^4) with the K^2 factor removed.
    ratio = Q((2*l+1)*d(l)**4, (2*l+3)*d(l+1)**4)
    assert ratio <= Q(1,(2*l+1)**4)
lines.append("PASS: same-parity and consecutive factorial cutoff gaps; complete-tail ratio estimate.")
lines.append("ALL EXACT CHECKS PASSED. Scope: finite algebra checks supporting the written analytic proof only.")
text = "\n".join(lines)+"\n"
(Path(__file__).resolve().parent / "nonlinear_exact_checks.log").write_text(text, encoding="utf-8", newline="\n")
print(text, end="")
