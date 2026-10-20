"""Exact rational certificate for the scoped P002 two-source exclusion.

Python standard library only. No floating-point evaluations are used.
The accompanying derivation supplies the full analytic tail inequalities.
Run from any directory: python path/to/exact_certificate_002.py
Writes only certificate_002.json beside this script.
"""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json


def qstr(x):
    return str(x.numerator) + "/" + str(x.denominator)


def bernstein(coeff, left, right):
    n = len(coeff) - 1
    c = [
        sum((coeff[m] * comb(m, j) * left ** (m-j)
             * (right-left) ** j for m in range(j, n+1)), Q(0))
        for j in range(n+1)
    ]
    return [
        sum((c[j] * Q(comb(i, j), comb(n, j))
             for j in range(i+1)), Q(0))
        for i in range(n+1)
    ]


def certify(coeff, left, right, sign, depth=0):
    b = bernstein(coeff, left, right)
    good = min(b) > 0 if sign == 1 else max(b) < 0
    if good:
        return [{
            "left": qstr(left), "right": qstr(right),
            "min_bernstein": qstr(min(b)), "max_bernstein": qstr(max(b)),
            "bernstein": [qstr(v) for v in b],
            "strict_sign": sign, "depth": depth,
        }]
    assert depth < 30, "Unresolved interval: no conclusion is permitted."
    mid = (left + right) / 2
    return (certify(coeff, left, mid, sign, depth+1)
            + certify(coeff, mid, right, sign, depth+1))


lower = [Q(0)] + [
    Q((-1)**m * (2-4**m), factorial(m)**2) for m in range(1, 31)
] + [Q(-2, factorial(31)**2)]
upper = [Q(0)] + [
    Q((-1)**m * (2-4**m), factorial(m)**2) for m in range(1, 31)
] + [Q(4**31, factorial(31)**2)]
positive = certify(lower, Q(9, 16), Q(49, 64), 1)
negative = certify(upper, Q(1), Q(25, 4), -1)

# Bound Euler's constant by elementary integral comparison.
# H_n-log(n)-1/n < gamma < H_n-log(n).
N = 10
log2_lo = 2 * sum((Q(1, 3)**(2*j+1) / (2*j+1)
                  for j in range(N)), Q(0))
log2_hi = log2_lo + 2*Q(1, 3)**(2*N+1) / ((2*N+1)*(1-Q(1, 9)))
H32 = sum((Q(1, j) for j in range(1, 33)), Q(0))
gamma_lo = H32 - 5*log2_hi - Q(1, 32)
gamma_hi = H32 - 5*log2_lo
assert Q(1, 2) < gamma_lo < gamma_hi < Q(3, 5)

t = Q(49, 64)
jlo = 1-t+t*t/4-t**3/36
slo = t-3*t*t/8+11*t**3/216-25*t**4/6912
ylo = Q(7, 11)*(jlo/3+slo)
assert jlo > 0
assert ylo > Q(7, 16)
derivative_floor = 1-Q(1, 5)-Q(13, 20)-Q(25, 864)
assert derivative_floor == Q(523, 4320) > 0
assert Q(4, 21) < Q(49, 256)  # 2/sqrt(21) < 7/16.

certificate = {
    "arithmetic": "fractions.Fraction: integer/rational only; no float",
    "J_lower_degree": 31, "J_upper_degree": 30,
    "lower_polynomial_coefficients": [qstr(x) for x in lower],
    "upper_polynomial_coefficients": [qstr(x) for x in upper],
    "positive_intervals": positive,
    "negative_intervals": negative,
    "gamma": {"lower": qstr(gamma_lo), "upper": qstr(gamma_hi),
              "log2_lower": qstr(log2_lo), "log2_upper": qstr(log2_hi)},
    "Y0_at_7_over_4_lower": qstr(ylo),
    "Y0_at_7_over_4_margin_above_7_over_16": qstr(ylo-Q(7, 16)),
    "scaled_Y0_derivative_lower": qstr(derivative_floor),
    "assertions_passed": True,
}
out = Path(__file__).resolve().parent / "certificate_002.json"
out.write_text(json.dumps(certificate, indent=2)+"\n", encoding="utf-8")
print("Exact rational certificate: PASS")
print("Positive Delta range [3/2,7/4]:", len(positive), "Bernstein interval(s)")
print("Negative Delta range [2,5]:", len(negative), "Bernstein interval(s)")
print("Y0(7/4) lower minus 7/16 =", qstr(ylo-Q(7, 16)))
print("Scaled Y0 derivative lower =", qstr(derivative_floor))
print("Certificate:", out.name)
