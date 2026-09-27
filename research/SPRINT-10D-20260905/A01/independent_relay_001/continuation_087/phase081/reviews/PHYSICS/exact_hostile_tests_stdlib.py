"""Exact rational Laurent arithmetic for the resonant-shell hostile tests.

No external packages.  t denotes k*r; P is a formal indeterminate whose
specialization is pi.  Evaluation uses only sin(pi)=0 and cos(pi)=-1.
The script checks the ODE and an antiderivative by coefficient arithmetic.
It does not certify a scattering obstacle pair.
"""
from fractions import Fraction as Q
import json

def clean(p):
    return {n: Q(v) for n, v in p.items() if v}

def add(*ps):
    out = {}
    for p in ps:
        for n, v in p.items():
            out[n] = out.get(n, Q(0)) + v
    return clean(out)

def scale(p, c, shift=0):
    return clean({n+shift: c*v for n, v in p.items()})

def deriv(p):
    return clean({n-1: n*v for n, v in p.items()})

# A pair (A,B) represents A(t)*sin(t)+B(t)*cos(t).
def trig_deriv(pair):
    A, B = pair
    return (add(deriv(A), scale(B, -1)), add(A, deriv(B)))

def trig_add(*pairs):
    return (add(*(p[0] for p in pairs)), add(*(p[1] for p in pairs)))

def trig_scale(pair, c, shift=0):
    return (scale(pair[0], c, shift), scale(pair[1], c, shift))

def at_pi(pair):
    # sin(pi)=0, cos(pi)=-1, t=pi.  Returned polynomial variable is P=pi.
    return scale(pair[1], -1)

def encoded(p):
    return {str(n): str(v) for n, v in sorted(p.items())}

f = ({-1: Q(1)}, {})                       # sin(t)/t
fp = trig_deriv(f)
fpp = trig_deriv(fp)
ode = trig_add(fpp, trig_scale(fp, 2, -1), f)
assert ode == ({}, {})
assert at_pi(f) == {}
assert at_pi(fp) == {-1: Q(-1)}
# S_in=-a*f(k*r), so derivative at r=a is -(a*k)*f'(pi)=-pi*f'(pi).
inside_normal = scale(at_pi(fp), -1, 1)
assert inside_normal == {0: Q(1)}
# Primitive of t*sin(t): sin(t)-t*cos(t).
primitive = ({0: Q(1)}, {1: Q(-1)})
assert trig_deriv(primitive) == ({1: Q(1)}, {})
upper_integral = at_pi(primitive)
assert upper_integral == {1: Q(1)}
# Lower primitive is sin(0)-0*cos(0)=0.  Source pairing / (4*pi*a^2)
# equals (1/pi)*integral_0^pi t*sin(t) dt.
normalized_source_pairing = scale(upper_integral, 1, -1)
assert normalized_source_pairing == {0: Q(1)}
print(json.dumps({
    "arithmetic": "Python standard-library Fraction; exact Laurent coefficients",
    "special_value_assumptions": ["sin(pi)=0", "cos(pi)=-1", "sin(0)=0", "cos(0)=1", "a*k=pi"],
    "ode_sine_residual": encoded(ode[0]),
    "ode_cosine_residual": encoded(ode[1]),
    "boundary_value": encoded(at_pi(f)),
    "inside_normal_derivative_of_layer": encoded(inside_normal),
    "outside_layer": "a*exp(i*k*r)*sin(k*a)/(k*r)=0 exactly",
    "outside_normal_derivative": 0,
    "all_direction_plane_wave_moment": "4*pi*a^2*sin(k*a)/(k*a)=0 exactly",
    "source_mass": "4*pi*a^2 > 0",
    "compact_cutoff_pairing_divided_by_source_mass": encoded(normalized_source_pairing),
    "scope": "auxiliary source and representation test on an actual admissible sphere; no distinct physical obstacle pair",
    "status": "ALL_EXACT_ASSERTIONS_PASSED"
}, indent=2))
