"""Small exact algebra checks only. No scattering/certificate replay/scan.

Reconstruct j_l,y_l sine/cosine polynomials by integer recurrences through
l=6, divide their two-wall determinant exactly by b-a, symmetrize, and
reduce using the seed equation. Uses Python standard-library rationals.
All writes are next to this script, in the assigned author C directory.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def clean(poly):
    return {m: F(c) for m, c in poly.items() if c}


def add(p, q):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, F(0)) + c
    return clean(out)


def scale(p, c):
    return clean({m: c * v for m, v in p.items()})


def mul(p, q):
    out = {}
    for m, c in p.items():
        for n, d in q.items():
            e = tuple(a + b for a, b in zip(m, n))
            out[e] = out.get(e, F(0)) + c * d
    return clean(out)


def power(p, n):
    out = {(0,) * len(next(iter(p))): F(1)}
    for _ in range(n):
        out = mul(out, p)
    return out


def textpoly(p, names):
    terms = []
    for m in sorted(p, key=lambda e: (sum(e), e)):
        terms.append(str(p[m]) + "".join(
            "*" + name + ("^" + str(e) if e != 1 else "")
            for name, e in zip(names, m) if e))
    return " + ".join(terms) or "0"


one = {(0,): F(1)}
x = {(1,): F(1)}
x2 = {(2,): F(1)}
A = [one, one]
B = [{}, scale(x, -1)]
for ell in range(1, 6):
    A.append(add(scale(A[-1], 2 * ell + 1), scale(mul(x2, A[-2]), -1)))
    B.append(add(scale(B[-1], 2 * ell + 1), scale(mul(x2, B[-2]), -1)))


def lift(p, which):
    return {((m[0], 0) if which == "a" else (0, m[0])): c
            for m, c in p.items()}


def divide_b_minus_a(p):
    remainder = dict(p)
    quotient = {}
    divisor = {(0, 1): F(1), (1, 0): F(-1)}
    while remainder and max(e[1] for e in remainder) > 0:
        degree = max(e[1] for e in remainder)
        term = {(i, j - 1): c for (i, j), c in remainder.items() if j == degree}
        quotient = add(quotient, term)
        remainder = add(remainder, scale(mul(term, divisor), -1))
    assert not remainder, remainder
    assert mul(quotient, divisor) == p
    return quotient


# h=a^2+b^2 and p=ab. S_even[m]=a^(2m)+b^(2m).
ph = {(1, 0): F(1)}
hh = {(0, 1): F(1)}
S_even = [{(0, 0): F(2)}, hh]
for m in range(2, 7):
    S_even.append(add(mul(hh, S_even[-1]), scale(mul(power(ph, 2), S_even[-2]), -1)))


def symmetrize(p):
    out = {}
    for (i, j), c in p.items():
        assert p.get((j, i), F(0)) == c
        if i == j:
            out = add(out, {(i, 0): c})
        elif i > j:
            assert (i - j) % 2 == 0
            out = add(out, scale(mul(power(ph, j), S_even[(i - j) // 2]), c))
    return out


def substitute_h(p):
    # h=s^2-2p=(2p^2+25p+75)/5 at the frozen seed.
    seed_h = {(0,): F(15), (1,): F(5), (2,): F(2, 5)}
    out = {}
    for (i, j), c in p.items():
        out = add(out, scale(mul({(i,): F(1)}, power(seed_h, j)), c))
    return out


rows = []
reduced = []
for ell in range(1, 7):
    determinant = add(mul(lift(A[ell], "b"), lift(B[ell], "a")),
                      scale(mul(lift(B[ell], "b"), lift(A[ell], "a")), -1))
    quotient = divide_b_minus_a(determinant)
    symmetric = symmetrize(quotient)
    red = substitute_h(symmetric)
    reduced.append(red)
    rows.append({"ell": ell, "A_l(x)": textpoly(A[ell], ["x"]),
                 "B_l(x)": textpoly(B[ell], ["x"]),
                 "Q_l(p,h)": textpoly(symmetric, ["p", "h"]),
                 "Q_l_at_seed(p)": textpoly(red, ["p"])})

expected = [
    {(0,): F(1)},
    {(0,): F(9), (1,): F(3)},
    {},
    {(0,): F(-4725), (1,): F(-3150), (2,): F(-600), (3,): F(-32)},
    {(0,): F(-382725), (1,): F(-255150), (2,): F(-48195),
     (3,): F(-2457), (4,): F(-9, 5)},
    {(0,): F(-39293100), (1,): F(-23856525), (2,): F(-3206385),
     (3,): F(163863), (4,): F(189126, 5), (5,): F(5901, 5)}]
assert reduced == expected

positive_bound = F(163863) * 5 + F(189126, 5) * 25 + F(5901, 5) * 125
assert positive_bound == 1912470 < 3206385

# Polynomial long division of x^4(1-x)^4 by 1+x^2.
numerator = {(4,): F(1), (5,): F(-4), (6,): F(6), (7,): F(-4), (8,): F(1)}
denominator = {(0,): F(1), (2,): F(1)}
rem, quotient = dict(numerator), {}
while max(e[0] for e in rem) >= 2:
    degree = max(e[0] for e in rem)
    term = {(degree - 2,): rem[(degree,)]}
    quotient = add(quotient, term)
    rem = add(rem, scale(mul(term, denominator), -1))
assert rem == {(0,): F(-4)}
integral_poly = sum((c / (e[0] + 1) for e, c in quotient.items()), F(0))
assert integral_poly == F(22, 7)
lower_atan = sum((F((-1) ** j, 2 * j + 1) for j in range(8)), F(0))
assert lower_atan > F(3, 4)
assert F(22, 7) ** 2 < 10
assert F(22, 7) ** 2 + 5 == F(27, 7) ** 2

# Coarse widening of OLD compatibility data; no certificate rerun.
norm08 = sum(v * v for v in (241, 263, 873, 731))
norm09 = sum(v * v for v in (203, 318, 407, 843))
assert norm08 == 1423740 < 1200 ** 2
assert norm09 == 1018631 < 1010 ** 2
assert F(53365, 1200) > 40 and F(41181, 1010) > 40

beta_fixed = F(2, 25) ** 2 / (1 + F(9, 100) ** 2 + F(1, 10) ** 2)
beta_extended = F(2, 25) ** 2 / (1 + F(9, 100) ** 2 + F(3, 20) ** 2)
assert beta_fixed == F(64, 10181)
assert beta_extended == F(32, 5153)

result = {
    "scope": "Exact rational identities only; source/data certificates were not executed",
    "recurrence": "A_(l+1)=(2l+1)A_l-x^2 A_(l-1), identically for B",
    "determinant": "phi_l(b)=(b-a) Q_l/(ab)^(l+1) when b-a=2n*pi",
    "seed_substitution": "h=a^2+b^2=(2p^2+25p+75)/5",
    "radial_rows": rows,
    "Q6_positive_coefficient_upper": str(positive_bound),
    "Q6_remaining_negative_p2_margin": str(F(3206385) - positive_bound),
    "pi_upper_division_polynomial": textpoly(quotient, ["x"]),
    "pi_upper_remainder": "-4/(1+x^2)",
    "pi_upper_polynomial_integral": str(integral_poly),
    "pi_lower_eight_terms": str(lower_atan),
    "pi_lower_margin_over_3_4": str(lower_atan - F(3, 4)),
    "old_boundary_frobenius_squares": [norm08, norm09],
    "beta_squared_v_1_10": str(beta_fixed),
    "beta_squared_v_up_to_3_20": str(beta_extended),
    "all_assertions_passed": True,
}
payload = json.dumps(result, indent=2) + "\n"
Path(__file__).with_name("exact_checks.json").write_text(payload, encoding="utf-8")
print(payload, end="")
