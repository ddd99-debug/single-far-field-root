"""Exact rational transcription tests; not substitutes for all-degree proofs.

Standard library only. No floating arithmetic, special-function packages,
native verifier, or first-order finite matrix computation is used.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for j, c in enumerate(p):
        r[j] += c
    for j, c in enumerate(q):
        r[j] += c
    return trim(r)


def scale(p, c):
    return trim([F(c) * x for x in p])


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for j, c in enumerate(p):
        for k, d in enumerate(q):
            r[j + k] += c * d
    return trim(r)


def der(p):
    return trim([j * p[j] for j in range(1, len(p))] or [F(0)])


def integ(p):
    return sum((2 * p[j] / (j + 1) for j in range(0, len(p), 2)), F(0))


MAX_DEGREE = 64
P = [[F(1)], [F(0), F(1)]]
for l in range(1, MAX_DEGREE):
    P.append(scale(add(scale(mul([0, 1], P[-1]), 2*l+1),
                       scale(P[-2], -l)), F(1, l+1)))

checks_D = []
checks_norm = []
for n in range(1, MAX_DEGREE+1):
    dp = der(P[n])
    norm = integ(mul([1, 0, -1], mul(dp, dp)))
    exact_norm = F(2*n*(n+1), 2*n+1)
    assert norm == exact_norm
    checks_norm.append(n)
    if n >= 3:
        # Divide the Condon–Shortley identity by -sqrt(1-t^2).
        lhs = mul([1, 0, -1], der(der(dp)))
        rhs = scale(dp, -(n-1)*(n-2))
        for j in range(1, n-1):
            if j % 2 == n % 2:
                rhs = add(rhs, scale(der(P[j]), 4*(2*j+1)))
        assert trim(lhs) == trim(rhs)
        checks_D.append(n)

# Moment map in basis (theta_x^2, theta_x theta_y, theta_y^2),
# after dividing its Gram matrix by 4*pi/15.
gram = [[F(3), F(0), F(1)],
        [F(0), F(1), F(0)],
        [F(1), F(0), F(3)]]
principal_minors = [gram[0][0], gram[0][0]*gram[1][1],
                    gram[1][1]*(gram[0][0]*gram[2][2]-gram[0][2]**2)]
assert principal_minors == [F(3), F(3), F(8)]

result = {
    "status": "PASS_EXACT_FINITE_TRANSCRIPTION_CHECKS",
    "arithmetic": "fractions.Fraction; no rounding or truncation error",
    "D_degrees": checks_D,
    "derivative_Legendre_norm_degrees": checks_norm,
    "scaled_Gram_principal_minors": [str(x) for x in principal_minors],
    "scope": "Finite exact angular checks only. All-degree identities, range theorem, "
             "and resonance proof are analytic in the companion report. "
             "No actual quadratic-forcing tail or nonlinear construction is certified."
}
path = Path(__file__).with_name("exact_angular_checks.json")
path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))

