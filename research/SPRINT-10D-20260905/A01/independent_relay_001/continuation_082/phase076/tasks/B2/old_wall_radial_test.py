"""Exact Laurent-polynomial check of the radial ODE in OLD_WALL_COUNTERTEST.md."""
from fractions import Fraction as F
import json


def add(*ps):
    out = {}
    for p in ps:
        for n, c in p.items():
            out[n] = out.get(n, F(0)) + c
    return {n: c for n, c in out.items() if c}


def scale(p, c, shift=0):
    return {n+shift: c*v for n, v in p.items() if c*v}


def diff(p):
    return {n-1: n*c for n, c in p.items() if n*c}


def trig_diff(pair):
    a, b = pair
    return add(diff(a), scale(b, -1)), add(a, diff(b))


f = ({-3: F(3), -1: F(-1)}, {-2: F(-3)})
fp = trig_diff(f)
fpp = trig_diff(fp)
res = tuple(add(fpp[j], scale(fp[j], 2, -1), f[j], scale(f[j], -6, -2))
            for j in (0, 1))
assert res == ({}, {})
print(json.dumps({
    "scope": "AUXILIARY altered-incidence old-wall countertest",
    "j2": "(3/t^3-1/t) sin(t)-3 cos(t)/t^2",
    "operator": "d^2/dt^2 + (2/t)d/dt + 1-6/t^2",
    "sin_coefficient_residual": res[0],
    "cos_coefficient_residual": res[1],
    "exact_radial_ODE_passed": True,
    "positive_root_at_npi_sign": "-3*(-1)^n/(n*pi)^2",
    "scope_limit": "This does not test the original coefficient-one plane incidence."
}, indent=2))
