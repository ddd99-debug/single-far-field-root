"""Exact rational check of the outgoing replacement identity, not a numerical proof.

No scattering data, parameter search, third-party package or network is used.
The all-degree proof is in PROOF.md Lemma 2.1. This check independently expands
the first thirteen finite Hankel polynomials to expose sign/index mistakes.
"""
from fractions import Fraction as F
from math import factorial
import json

ZERO = (F(0), F(0))
ONE = (F(1), F(0))
I = (F(0), F(1))

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def scale(p, a):
    return {e: mul(v, a) for e, v in p.items() if mul(v, a) != ZERO}

def plus(*ps):
    out = {}
    for p in ps:
        for e, v in p.items():
            out[e] = add(out.get(e, ZERO), v)
    return {e: v for e, v in out.items() if v != ZERO}

def derivative(p):
    return {e-1: (v[0]*e, v[1]*e) for e, v in p.items() if e}

def q_over_w(l):
    # Q_l(i/w)/w, after the common factor -i exp(iw) is removed.
    out, ipower = {}, ONE
    for m in range(l+1):
        coefficient = F(factorial(l+m), 2**m*factorial(m)*factorial(l-m))
        out[-m-1] = (coefficient*ipower[0], coefficient*ipower[1])
        ipower = mul(ipower, I)
    return out

def legendre_square_coefficients(l):
    ans = {l: F(l*l, (2*l+1)*(2*l-1))
              + F((l+1)**2, (2*l+1)*(2*l+3)),
           l+2: F((l+1)*(l+2), (2*l+1)*(2*l+3))}
    if l >= 2:
        ans[l-2] = F(l*(l-1), (2*l+1)*(2*l-1))
    return ans

checks = []
for l in range(13):
    p = q_over_w(l)
    lhs = plus(derivative(derivative(p)), scale(derivative(p), (F(0), F(2))),
               scale(p, (F(-1), F(0))))
    rhs_to_left = [scale(q_over_w(m), (coef, F(0)))
                   for m, coef in legendre_square_coefficients(l).items()]
    residual = plus(lhs, *rhs_to_left)
    if residual:
        raise AssertionError((l, residual))
    checks.append({"degree": l, "all_gaussian_rational_coefficients_zero": True})

print(json.dumps({"arithmetic": "exact Fraction pairs; no floating point",
                  "identity": "J_l'' + sum_m V_ml J_m = 0 at q=1 before orthonormal rescaling",
                  "scope": "finite sign/index check only; general proof remains analytic",
                  "checks": checks}, indent=2))
