"""Exact rational finite sums plus rigorous analytic infinite tails.

Uses only installed Python standard-library modules. Floating outputs are
diagnostic; every threshold assertion is a fractions.Fraction comparison.
The mathematical tail derivation is in SPHERE_EXTENSION_BOUNDS.md.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

BASE = Path(__file__).resolve().parent


def coefficient(ell, m):
    return Q(factorial(2*m) * factorial(ell+m),
             2**(2*m) * factorial(m)**2 * factorial(ell-m))


def square(ell, radius):
    return sum((coefficient(ell, m) / radius**(2*m+2)
                for m in range(ell+1)), Q(0))


def gradient_square(ell, radius):
    return sum((coefficient(ell, m) / radius**(2*m+2)
                * (1 + Q((m+1)*(2*m+1))/radius**2)
                for m in range(ell+1)), Q(0))


def moments(q, n):
    den = 1-q
    j0 = 1/den
    j1 = q/den**2
    j2 = q*(1+q)/den**3
    j3 = q*(1+4*q+q*q)/den**4
    return (j0, n*j0+j1,
            n*n*j0+2*n*j1+j2,
            n**3*j0+3*n*n*j1+3*n*j2+j3)


def rational_record(value):
    return {"numerator": str(value.numerator),
            "denominator": str(value.denominator)}


def calculate(name, a, radius, n, exp_upper, threshold, gradient=False):
    terms = []
    for ell in range(n):
        numerator = (gradient_square if gradient else square)(ell, radius)
        terms.append(Q(2*ell+1) * numerator / square(ell, a))
    finite = sum(terms, Q(0))
    q = (a/radius)**2
    m0, m1, m2, m3 = moments(q, n)
    tail = exp_upper * q**(n+1) * (2*m1 + m0)
    if gradient:
        tail += exp_upper * q**(n+1) * (
            4*m3 + 8*m2 + 5*m1 + m0) / radius**2
    total = finite+tail
    margin = threshold-total
    assert margin > 0, name
    record = {
        "name": name, "a": str(a), "radius": str(radius),
        "finite_terms": n, "exponential_upper": str(exp_upper),
        "gradient": gradient, "exact_threshold": str(threshold),
        "strict_inequality_verified": True,
        "finite_sum": rational_record(finite),
        "tail_upper": rational_record(tail),
        "total_upper": rational_record(total),
        "positive_margin": rational_record(margin),
        "diagnostic_float_total_upper": float(total),
        "diagnostic_float_tail_upper": float(tail),
    }
    print(name, "EXACT inequality:", "total_upper <", threshold)
    print("  diagnostic float total_upper =", float(total))
    print("  diagnostic float tail_upper =", float(tail))
    return record


results = [
    calculate("C13_squared", Q(3), Q(13), 30, Q(3**26), Q(5, 8)),
    calculate("C18over5_squared", Q(3), Q(18, 5), 80,
              Q(3**8), Q(25)),
    calculate("G18over5_squared", Q(3), Q(18, 5), 80,
              Q(3**8), Q(121), gradient=True),
]

(BASE / "sphere_extension_bounds.json").write_text(
    json.dumps({"arithmetic": "exact fractions plus proved analytic tails",
                "results": results}, indent=2) + "\n", encoding="utf-8")
print("All three exact rational inequalities passed.")

