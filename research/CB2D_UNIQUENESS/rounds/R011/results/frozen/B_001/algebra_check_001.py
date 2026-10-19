"""Exact polynomial author self-checks; no external packages or model calls.

Run from the workspace: python results/R011_B/algebra_check_001.py
This checks algebra in (5.3), (5.5), and (5.9), not PDE existence or X0.
"""

from fractions import Fraction

NAMES = ("u", "v", "e", "s", "eta", "gu2", "gv2", "dot")
N = len(NAMES)
ZERO_KEY = (0,) * N


def const(value):
    return {} if value == 0 else {ZERO_KEY: Fraction(value)}


def var(name):
    key = list(ZERO_KEY)
    key[NAMES.index(name)] = 1
    return {tuple(key): Fraction(1)}


def add(*terms):
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, Fraction(0)) + value
    return {key: value for key, value in result.items() if value}


def scale(term, coefficient):
    return {key: value * coefficient for key, value in term.items() if value * coefficient}


def mul(*terms):
    result = const(1)
    for term in terms:
        product = {}
        for ka, va in result.items():
            for kb, vb in term.items():
                key = tuple(a + b for a, b in zip(ka, kb))
                product[key] = product.get(key, Fraction(0)) + va * vb
        result = {key: value for key, value in product.items() if value}
    return result


def power(term, exponent):
    return mul(*(term for _ in range(exponent)))


def check(label, left, right):
    difference = add(left, scale(right, -1))
    if difference:
        raise AssertionError((label, difference))
    print("EXACT_POLYNOMIAL_CHECK_PASS:", label)


u, v, e, s, eta, gu2, gv2, dot = (var(name) for name in NAMES)
a = add(power(u, 2), power(e, 2))

# Denominators have been multiplied out. gu2, gv2, dot are independent
# formal gradient contractions, so this tests all their coefficients.
weak_difference = add(
    mul(power(a, 2), gv2),
    scale(mul(u, v, a, dot), -2),
    scale(mul(add(power(e, 2), scale(power(u, 2), -1)), power(v, 2), gu2), -1),
)
square_minus_defect = add(
    mul(power(a, 2), gv2),
    scale(mul(u, v, a, dot), -2),
    mul(power(u, 2), power(v, 2), gu2),
    scale(mul(power(e, 2), power(v, 2), gu2), -1),
)
check("5.3 square and nodal-defect sign", weak_difference, square_minus_defect)
check("5.3 eigenvalue residual numerator", add(a, scale(power(u, 2), -1)), power(e, 2))

b = add(u, eta)
ground_state_square = add(mul(power(b, 2), gv2), scale(mul(v, b, dot), -2), mul(power(v, 2), gu2))
ground_state_weak_difference = add(mul(power(b, 2), gv2), scale(add(scale(mul(v, b, dot), 2), scale(mul(power(v, 2), gu2), -1)), -1))
check("5.5 positive-nodal-domain square", ground_state_square, ground_state_weak_difference)
check("5.5 residual numerator", add(b, scale(u, -1)), eta)

# After putting rho^2=s^2-e^2, clear denominators in the elementary
# trigonometric-integral formulas. No numerical quadrature is used.
rho2 = add(power(s, 2), scale(power(e, 2), -1))
a_numerator = add(mul(e, power(rho2, 2)), scale(mul(power(e, 3), power(s, 2)), 3), scale(power(e, 5), -1), scale(mul(power(e, 2), power(s, 3)), -2))
check("5.9 A coefficient", a_numerator, mul(e, power(s, 2), power(add(s, scale(e, -1)), 2)))
b_numerator = add(power(rho2, 3), scale(mul(power(e, 3), power(s, 3)), 2), scale(mul(power(e, 4), power(s, 2)), -3), power(e, 6))
check("5.9 B coefficient", b_numerator, mul(power(s, 3), power(add(s, scale(e, -1)), 2), add(s, scale(e, 2))))
check("5.9 C coefficient", add(mul(e, power(s, 2)), scale(mul(power(e, 2), s), -1)), mul(e, s, add(s, scale(e, -1))))

print("Scope: author algebra self-check only; no PDE or original-target verification.")
