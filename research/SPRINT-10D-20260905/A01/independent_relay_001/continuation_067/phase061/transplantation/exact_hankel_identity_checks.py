"""Finite hostile audits of the all-l identity proved in WALL_ACCOUNTING.md.

These finite tests do not substitute for its recurrence proof.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json

def i_power(n):
    return [(1, 0), (0, 1), (-1, 0), (0, -1)][n % 4]

def mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])

def add(z, w):
    return (z[0]+w[0], z[1]+w[1])

checked_coefficients = 0
for ell in range(51):
    polynomial = []
    for m in range(ell + 1):
        coefficient = Q(factorial(ell+m), factorial(m)*factorial(ell-m)*2**m)
        ip = i_power(m)
        polynomial.append((coefficient*ip[0], coefficient*ip[1]))
    product = [(Q(0), Q(0)) for _ in range(2*ell+1)]
    for m, z in enumerate(polynomial):
        for n, w in enumerate(polynomial):
            product[m+n] = add(product[m+n], mul(z, (w[0], -w[1])))
    recurrence = Q(1)
    for power, coefficient in enumerate(product):
        if power % 2:
            expected = Q(0)
        else:
            m = power//2
            expected = Q(factorial(ell+m)*factorial(2*m),
                         factorial(ell-m)*factorial(m)**2*2**(2*m))
            assert expected == recurrence
            if m < ell:
                recurrence *= Q(2*m+1, 2*(m+1))*(ell*(ell+1)-m*(m+1))
        assert coefficient == (expected, Q(0)), (ell, power, coefficient, expected)
        checked_coefficients += 1
    for j in range(ell+1):
        ratio_without_t_power = Q(1)
        for s in range(j):
            ratio_without_t_power *= Q(2*(ell-s), 2*ell-s)
        assert 0 < ratio_without_t_power <= 1

payload = {"arithmetic": "exact integers and rational numbers",
           "range": "0 <= ell <= 50",
           "polynomial_coefficients_checked": checked_coefficients,
           "assertions": ["finite Hankel modulus polynomial equals positive factorial formula",
                          "same coefficients satisfy the displayed recurrence",
                          "top-term ratio bound has coefficient at most one"],
           "status": "all exact finite checks passed",
           "limitation": "The all-mode result rests on the general recurrence proof, not this finite range."}
output = json.dumps(payload, indent=2)
print(output)
Path(__file__).with_name("exact_hankel_identity_checks.json").write_text(output+"\n", encoding="utf-8")
