"""Verifier-owned exact rational reconstruction; no author modules imported.

The infinite polynomial tails use differentiation of rational generating
functions, independently of the author's forward-difference implementation.
All acceptance decisions use Fraction and integer square-root bounds.
"""
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BITS = 256
SCALE = 1 << BITS

def upper_sqrt(x):
    assert x >= 0
    n = (x.numerator * SCALE * SCALE) // x.denominator
    r = isqrt(n)
    if F(r * r, SCALE * SCALE) < x:
        r += 1
    assert F(r * r, SCALE * SCALE) >= x
    return F(r, SCALE)

def poly_mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c

def poly_value(p, t):
    v = F(0)
    for x in reversed(p):
        v = v * t + x
    return v

def power_tail(L, t, p):
    # sum_{l>=L} l^p t^l = t^L P_p(t)/(1-t)^(p+1).
    # P_{p+1} = [L+(p+1-L)t]P_p + t(1-t)P_p'.
    assert L >= 0 and 0 < t < 1 and p >= 0
    coeff = [F(1)]
    for k in range(p):
        nxt = [F(0)] * (len(coeff) + 1)
        for j, v in enumerate(coeff):
            nxt[j] += (L + j) * v
            nxt[j + 1] += (k + 1 - L - j) * v
        coeff = nxt
    return t**L * poly_value(coeff, t) / (1 - t)**(p + 1)

def polynomial_tail(L, t, coeff):
    return sum((c * power_tail(L, t, p) for p, c in enumerate(coeff)), F(0))

def double_factorial_odd(n):
    v = 1
    for j in range(1, n + 1, 2):
        v *= j
    return v

def raw(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator)}

N = 80
g0 = F(2710564338967, 10**12)
eps = F(1, 100000)
a, b = F(3), F(87, 20)
Rmin = 6 + g0 - eps
s, rho = Rmin - a, a / b
gamma = 1 - b*b / (2*(2*N+5))
out = 3 * rho**(N+1) / gamma
inp = 3**6 * a/s * upper_sqrt(polynomial_tail(N+1, (a/s)**2, [1, 2]))
E = out + inp
assert 16 * E < 1
l = N + 1
t0 = F((2*l+1) * 3**(2*l), double_factorial_odd(2*l+1)**2)
ftail = upper_sqrt(2*t0/(1-F(9, (2*l+1)*(2*l+3))))
db = 16 * (2*out + ftail) / (1-16*E)
w1 = [F(0), F(1,2), F(1,2)]
w2 = poly_mul(poly_mul([-1,1], [0,1]), poly_mul([1,1], [2,1]))
w2 = [v/F(8) for v in w2]
base = poly_mul(poly_mul([1,2], [1,2]), [1,2])
record = {"method": "rational generating-function differentiation; no author imports", "sqrt_bits": BITS, "beta_error_upper": raw(db)}
for name, weights, degree, slack in [("mu", w1, 7, F(1,10000)), ("mumu", w2, 11, F(1,10))]:
    weight_poly = poly_mul(base, poly_mul(weights, weights))
    assert len(weight_poly) - 1 == degree and weight_poly[-1] != 0
    kap2 = F(0)
    for l in range(1, N+1):
        gl = 1-F(9,2*(2*l+3))
        assert gl > 0
        kap2 += F((2*l+1)**3, 9) * poly_value(weights, l)**2 / gl**2
    low = upper_sqrt(kap2) * db
    tailsq = polynomial_tail(N+1, rho*rho, weight_poly)
    assert tailsq > 0
    high = F(10,3)/gamma * upper_sqrt(tailsq)
    total = low+high
    assert total < slack
    record[name] = {"degree": degree, "kappa_squared": raw(kap2), "low_upper": raw(low), "weighted_infinite_tail": raw(tailsq), "high_upper": raw(high), "total_upper": raw(total), "slack": str(slack), "exact_comparison_passed": True}
    print(name, "low display", float(low), "high display", float(high), "total display", float(total), "exact slack", slack, flush=True)
record["passed"] = True
(ROOT / "independent_derivative_budget.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
print("INDEPENDENT_RATIONAL_DERIVATIVE_BUDGET_PASS")
