"""Exact coefficient spot-checks for R009 R1 004.
No floating point, scattering, physical density changes, or proof certification.
Coefficients below have kappa**m factored out, so no physical k is selected.
The all-m proof is in PERSONAL_RECONSTRUCTION_004.md.
"""
from fractions import Fraction
from math import factorial
import json

count = 16
j = [Fraction((-1) ** m, factorial(m) ** 2) for m in range(count + 2)]
h = [Fraction(0)]
for m in range(1, count + 2):
    h.append(h[-1] + Fraction(1, m))
q = [h[m] * j[m] for m in range(count + 2)]
rows = []
for n in range(count + 1):
    residual_j = (n + 1) ** 2 * j[n + 1] + j[n]
    residual_q = (n + 1) ** 2 * q[n + 1] + q[n]
    expected_jprime = (n + 1) * j[n + 1]
    assert residual_j == 0
    assert residual_q == expected_jprime
    rows.append({
        "n": n,
        "LJ_normalized_coefficient": str(residual_j),
        "LQ_normalized_coefficient": str(residual_q),
        "Jprime_normalized_coefficient": str(expected_jprime),
        "exact": True,
    })
# G = E(r^2) - J(r^2) log(r)/(2 pi)
# The coefficient of kappa*r^2*log(r)/(2*pi) is -j[1] = 1.
assert -j[1] == 1
# Fourier principal coefficient 1/2, modulus square coefficient 1/4;
# the two-wall functional uses inner minus outer.
quadratic_coefficient = -(Fraction(1, 2) ** 2)
assert quadratic_coefficient == Fraction(-1, 4)
print(json.dumps({
    "method": "exact rational coefficient spot-check",
    "physical_k_selected": False,
    "range": [0, count],
    "rows": rows,
    "normalized_first_r2log_coefficient": str(-j[1]),
    "outer_quadratic_coefficient": str(quadratic_coefficient),
    "scope": "finite exact algebra check only; not a theorem certificate",
}, indent=2))

