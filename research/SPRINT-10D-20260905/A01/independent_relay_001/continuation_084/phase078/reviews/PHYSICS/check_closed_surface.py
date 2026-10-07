"""Independent PHYSICS hostile calculation. Standard library only.

Exact finite Laurent-trigonometric algebra audits radial ODEs. Quadrature
below is only a reproducibility diagnostic, never a numerical certificate.
"""
from fractions import Fraction as Q
import cmath
import json
import math


def add(*terms):
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, Q(0)) + value
    return {key: value for key, value in result.items() if value}


def mul(term, coefficient=1, shift=0):
    return {(kind, power + shift): value * Q(coefficient)
            for (kind, power), value in term.items() if value * coefficient}


def derivative(term):
    result = {}
    for (kind, power), value in term.items():
        result = add(result, {(kind, power - 1): value * power})
        other, sign = ("cos", 1) if kind == "sin" else ("sin", -1)
        result = add(result, {(other, power): value * sign})
    return result


def substitute_sin_equals_t_cos(term):
    result = {}
    for (kind, power), value in term.items():
        key = ("cos", power + (kind == "sin"))
        result = add(result, {key: value})
    return result


j0 = {("sin", -1): Q(1)}
j1 = {("sin", -2): Q(1), ("cos", -1): Q(-1)}
exact = {}
for degree, term in [(0, j0), (1, j1)]:
    radial_ode = add(mul(derivative(derivative(term)), shift=2),
                     mul(derivative(term), 2, 1),
                     mul(term, shift=2), mul(term, -degree * (degree + 1)))
    assert not radial_ode, radial_ode
    exact[f"l{degree}_radial_ode_zero"] = True
assert not substitute_sin_equals_t_cos(j1)
assert not substitute_sin_equals_t_cos(add(derivative(j1), {("cos", 0): Q(-1)}))
exact["j1_root_value_zero_and_derivative_cos"] = True
# Full-sphere factor at a=pi/(2k):
# f*(4*pi*a^2)*k*j0'(ka) = (2/pi)*(pi^3/k^2)*k*(-4/pi^2).
coefficient = Q(2) * Q(1) * Q(-4)
pi_power = -1 + 3 - 2
k_power = -2 + 1
assert (coefficient, pi_power, k_power) == (Q(-8), 0, -1)
exact["each_l0_nonresonant_channel"] = "-8/k"
exact["full_moment"] = "(-8/k)-(-8/k)=0"


def simpson(f, count=8192):
    step = 2.0 / count
    value = f(-1) + f(1)
    for index in range(1, count):
        value += (4 if index % 2 else 2) * f(-1 + index * step)
    return value * step / 3


diagnostics = []
for k in [0.7, 1.0, 2.3]:
    a = math.pi / (2 * k)
    f, q = 2 / math.pi, -4 * k / (math.pi * math.pi)
    normal_channel = 2 * math.pi * a * a * q * simpson(lambda t: cmath.exp(-1j * k * a * t))
    value_channel = 2 * math.pi * a * a * f * simpson(lambda t: -1j * k * t * cmath.exp(-1j * k * a * t))
    expected = -8 / k
    assert abs(normal_channel - expected) < 1e-10
    assert abs(value_channel - expected) < 1e-10
    diagnostics.append({"k": k, "value_channel": [value_channel.real, value_channel.imag],
                        "normal_channel": [normal_channel.real, normal_channel.imag],
                        "expected": expected, "difference_abs": abs(value_channel - normal_channel)})

lo, hi = math.pi + 0.1, 1.5 * math.pi - 0.01
for _ in range(100):
    mid = (lo + hi) / 2
    # sin(alpha)-alpha*cos(alpha) is positive before, negative after first root.
    if math.sin(mid) - mid * math.cos(mid) > 0:
        lo = mid
    else:
        hi = mid
alpha = (lo + hi) / 2
moment_l1 = 2 * math.pi * alpha * alpha * math.cos(alpha) * simpson(lambda t: t * cmath.exp(-1j * alpha * t))
assert abs(moment_l1) < 1e-10
print(json.dumps({"status": "EXECUTED_DIAGNOSTIC_NOT_CERTIFICATE", "exact_algebra": exact,
                  "quadrature_l0": diagnostics,
                  "l1": {"alpha_approx": alpha, "equation_residual": math.sin(alpha)-alpha*math.cos(alpha),
                         "full_sphere_moment_abs": abs(moment_l1)},
                  "scope": "Auxiliary surface-source model; original obstacle problem unresolved"}, indent=2))
