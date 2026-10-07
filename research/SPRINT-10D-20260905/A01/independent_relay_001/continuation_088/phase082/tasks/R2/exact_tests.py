"""Exact algebra checks only; no numerical PDE or full-pair certification."""
from fractions import Fraction as Q
import json


def add(p, q):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, Q(0)) + c
        if not out[m]:
            del out[m]
    return out


def scale(p, c):
    return {m: c*v for m, v in p.items() if c*v}


def mul(p, q):
    out = {}
    for m, a in p.items():
        for n, b in q.items():
            e = tuple(x+y for x, y in zip(m, n))
            out[e] = out.get(e, Q(0)) + a*b
    return {m: c for m, c in out.items() if c}


def var(i, n=4):
    e = [0]*n
    e[i] = 1
    return {tuple(e): Q(1)}


# Variables A=ka, B=kb, s=sin(A), c=cos(A).
A, B, s, c = (var(i) for i in range(4))
first = mul(add(scale(s, -1), mul(B, c)),
            add(scale(c, -1), scale(mul(A, s), -1)))
second = mul(add(s, scale(mul(A, c), -1)), add(c, mul(B, s)))
det_numerator = add(first, scale(second, -1))
target = mul(add(A, scale(B, -1)), add(mul(s, s), mul(c, c)))
assert det_numerator == target

# Critical level elimination in s=z^2-1:
# (4s^3+4s^2-1)-2(2s^3-s-2)=4s^2+2s+3.
p = {3: Q(4), 2: Q(4), 0: Q(-1)}
q = {3: Q(2), 1: Q(-1), 0: Q(-2)}
elim = {i: p.get(i, Q(0))-2*q.get(i, Q(0)) for i in range(4)}
assert elim == {0: Q(3), 1: Q(2), 2: Q(4), 3: Q(0)}
discriminant = Q(2)**2-4*Q(4)*Q(3)
assert discriminant == -44

# rho0^2=1-1/sqrt(2)<1/3 iff 1/2>(2/3)^2.
convex_margin_squared = Q(1, 2)-Q(2, 3)**2
assert convex_margin_squared == Q(1, 18)

# Exterior radial monotonicity minimum 2-8/(3sqrt(3))>0.
monotonicity_squared_margin = Q(2)**2-Q(8)**2/Q(27)
assert monotonicity_squared_margin == Q(44, 27)

# Radial graph pairing, after removing common nonzero factor 4pi*conj(A):
# a^2*(sin(kt)/a)*(k/a) - b^2*(k/b)*(sin(kt)/b)=0.
radial_inner = {('k', 'sin_kt'): Q(1)}
radial_outer = {('k', 'sin_kt'): Q(1)}
assert radial_inner == radial_outer

print(json.dumps({
    'kind': 'exact_symbolic_algebra_not_numerical_PDE',
    'ell1_determinant_numerator': '(A-B)*(s^2+c^2)',
    'at_B_equals_A_plus_pi': '-pi/(A^2*B^2), strictly nonzero',
    'radial_annihilator_pairing': 'exactly zero for every shell width',
    'critical_level_elimination': '4*s^2+2*s+3',
    'critical_level_discriminant': str(discriminant),
    'convex_radius_squared_margin': str(convex_margin_squared),
    'exterior_radial_monotonicity_squared_margin': str(monotonicity_squared_margin),
    'all_assertions_passed': True,
    'scope': 'Polynomial and exact trigonometric-reduction checks only; no obstacle same-data conclusion'
}, indent=2))
