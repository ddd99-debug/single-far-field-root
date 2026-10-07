"""Exact sphere-moment checks for PROOF.md Lemma 4, using stdlib only.

This checks a finite polynomial calculation, not the PDE remainder,
force-free existence theorem, or original inverse problem.
Run from the isolated generation workspace with the permitted interpreter.
"""
from fractions import Fraction as F
import json

ZERO = (0, 0, 0)

def const(c):
    return {ZERO: F(c)} if c else {}

def add(*terms):
    ans = {}
    for term in terms:
        for power, value in term.items():
            ans[power] = ans.get(power, F(0)) + value
    return {p: c for p, c in ans.items() if c}

def scale(c, term):
    return {p: F(c) * v for p, v in term.items() if c * v}

def mul(a, b):
    ans = {}
    for p, c in a.items():
        for q, e in b.items():
            power = tuple(x + y for x, y in zip(p, q))
            ans[power] = ans.get(power, F(0)) + c * e
    return {p: c for p, c in ans.items() if c}

def dot(a, b):
    return add(*(mul(x, y) for x, y in zip(a, b)))

def double_factorial(n):
    ans = 1
    while n > 0:
        ans *= n
        n -= 2
    return ans

def mean(poly):
    """Integral over S^2 divided by 4*pi, using exact monomial moments."""
    ans = F(0)
    for power, coefficient in poly.items():
        if any(p % 2 for p in power):
            continue
        numerator = 1
        for p in power:
            numerator *= double_factorial(p - 1)
        ans += coefficient * F(numerator, double_factorial(sum(power) + 1))
    return ans

omega = [{tuple(1 if i == j else 0 for i in range(3)): F(1)} for j in range(3)]

def cross_stress_flux(P, Q):
    pn, qn, pq = dot(P, omega), dot(Q, omega), dot(P, Q)
    return [add(mul(P[i], qn), mul(Q[i], pn), scale(-1, mul(pq, omega[i])))
            for i in range(3)]

records = []
for r in [F(5, 4), F(3, 2), F(2), F(3), F(7, 2)]:
    P = [scale(1 / r**2, w) for w in omega]
    # Leading and beta cross terms are multiples of this radial tensor.
    radial = cross_stress_flux(P, P)
    assert [mean(x) for x in radial] == [F(0)] * 3
    for axis in range(3):
        a = [const(1 if i == axis else 0) for i in range(3)]
        an = dot(a, omega)
        Q = [add(scale(1 - 1 / r**3, a[i]),
                 scale(3 / r**3, mul(an, omega[i]))) for i in range(3)]
        flux = cross_stress_flux(P, Q)
        normalized = [r**2 * mean(x) for x in flux]
        expected = [F(1 if i == axis else 0) for i in range(3)]
        assert normalized == expected
        # Minus area scaling gives force/(4*pi*epsilon) = -a.
        force_coefficient = [-v for v in normalized]
        assert force_coefficient == [-v for v in expected]
        records.append({"r": str(r), "axis": axis,
                        "force_over_4pi_epsilon": list(map(str, force_coefficient))})

# Boundary torque of any scalar radial traction is identically zero.
for i, j in [(0, 1), (1, 2), (2, 0)]:
    assert add(mul(omega[i], omega[j]), scale(-1, mul(omega[j], omega[i]))) == {}

print(json.dumps({"status": "PASS", "arithmetic": "fractions.Fraction",
                  "force_checks": len(records), "radial_flux_checks": 5,
                  "torque_checks": 3, "records": records,
                  "scope": "Exact spherical polynomial algebra only; no PDE or original-goal certificate."},
                 indent=2))
