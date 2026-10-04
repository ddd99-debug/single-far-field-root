"""Tiny exact Laurent/rational check; no floating-point or scattering work.

Write A=|alpha|/beta, Q=Qbar, x=exp(-sigma), z=unit-circle variable.
Clear the positive denominator 1+A*Q**3 before checking coefficients.
All polynomial coefficients below are fractions; exponents are integers.
"""
from fractions import Fraction as F


def add(*polys):
    result = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            result[exponent] = result.get(exponent, F(0)) + coefficient
    return {e: c for e, c in result.items() if c}


def mul(left, right):
    result = {}
    for e, c in left.items():
        for f, d in right.items():
            power = tuple(a + b for a, b in zip(e, f))
            result[power] = result.get(power, F(0)) + c * d
    return {e: c for e, c in result.items() if c}


def monomial(c, a=0, q=0, x=0, z=0):
    return {(a, q, x, z): F(c)}


def p3_of_mu(mu):
    return add(mul(monomial(F(5, 2)), mul(mul(mu, mu), mu)),
               mul(monomial(F(-3, 2)), mu))


mu_sigma = add(monomial(F(1, 2), x=-1, z=1),
               monomial(F(1, 2), x=1, z=-1))
mu_H = add(monomial(F(1, 2), q=-1, x=-1, z=1),
           monomial(F(1, 2), q=1, x=1, z=-1))
actual = mul(monomial(F(16, 5), q=3, x=3, z=-3),
             add(mul(monomial(1, a=1), p3_of_mu(mu_sigma)),
                 p3_of_mu(mu_H)))
expected = add(
    monomial(1), monomial(1, a=1, q=3),
    monomial(F(3, 5), a=1, q=3, x=2, z=-2),
    monomial(F(3, 5), q=2, x=2, z=-2),
    monomial(F(3, 5), a=1, q=3, x=4, z=-4),
    monomial(F(3, 5), q=4, x=4, z=-4),
    monomial(1, a=1, q=3, x=6, z=-6),
    monomial(1, q=6, x=6, z=-6))
assert actual == expected
print("EXACT_LAURENT_IDENTITY=PASS")
for exponent, coefficient in sorted(actual.items()):
    print(f"(A,Q,x,z) exponents {exponent}: {coefficient}")

A_bound = F(21, 800)
Q_bound = F(21, 200)
bound = (F(3, 5) * (Q_bound**2 + A_bound * Q_bound**3)
         + F(3, 5) * (A_bound * Q_bound**3 + Q_bound**4)
         + (A_bound * Q_bound**3 + Q_bound**6))
assert bound < F(7, 1000) < 1
print(f"UNIFORM_OFF_CONSTANT_UPPER_BOUND={bound}")
print(f"STRICT_COMPARISON={bound} < 7/1000 < 1")
print("FLOATING_POINT_OPERATIONS=0")
