"""Standard-library smoke checks; these floating checks are NOT certificates.

Exact theorem arguments are in FULL_ARGUMENT_V1.md. No third-party packages.
"""
import cmath
import json
import math
from pathlib import Path


def simpson(fun, left, right, n=20000):
    assert n % 2 == 0
    step = (right - left) / n
    result = fun(left) + fun(right)
    result += 4 * sum(fun(left + step * j) for j in range(1, n, 2))
    result += 2 * sum(fun(left + step * j) for j in range(2, n, 2))
    return result * step / 3


k, a, eps = 1.3, 0.7, 0.2
tau = (15 - math.sqrt(33)) / 16
r0 = a * math.sqrt(tau)
h = lambda rho: 4 * eps * (1 - rho * rho / (a * a))
t = lambda rho: eps * math.sqrt(1 - rho * rho / (2 * a * a))
rho, z = 0.2, 0.4
s = cmath.sqrt(rho * rho + (z - 1j * a) ** 2)
f = lambda s: cmath.exp(1j * k * s) / s
fp = lambda s: cmath.exp(1j * k * s) * (1j * k * s - 1) / (s * s)
hidden_delta = f(s) - f(-s)
hidden_exact = 2 * cmath.cos(k * s) / s
hidden_dz = (fp(s) + fp(-s)) * (z - 1j * a) / s
hidden_dz_exact = -2 * (k * s * cmath.sin(k * s) + cmath.cos(k * s)) * (z - 1j * a) / s**3
b = math.sqrt(a * a - rho * rho)
value_jump = f(-1j * b) - f(1j * b)
normal_jump = fp(-1j * b) * a / b + fp(1j * b) * a / b
normal_formula = 2 * a * (math.cosh(k * b) - k * b * math.sinh(k * b)) / b**3
value_formula = 2j * math.cosh(k * b) / b
source_axial = {}
for mu in (-1, 1):
    # Formula (6), transformed from rho to b: both contributions are retained.
    normal = -4 * math.pi * math.cosh(k * a)
    double = -4 * math.pi * mu * k * simpson(lambda v: math.cosh(k * v), 0, a)
    expected = -4 * math.pi * math.exp(mu * k * a)
    source_axial[str(mu)] = {
        "normal_layer_with_rim": normal,
        "value_double_layer": double,
        "sum": normal + double,
        "expected": expected,
        "absolute_error": abs(normal + double - expected),
    }
checks = {
    "scope": "floating smoke checks only; not CERTIFIED_NUMERIC",
    "parameters": {"k": k, "a": a, "epsilon": eps},
    "tau_root_polynomial_error": abs(8 * tau * tau - 15 * tau + 6),
    "hidden_boundary_gap_error": abs(h(r0) - 2 * t(r0)),
    "sample_in_hidden_H": rho < r0 and t(rho) < z < h(rho) - t(rho),
    "hidden_value_identity_error": abs(hidden_delta - hidden_exact),
    "hidden_same_normal_identity_error": abs(hidden_dz - hidden_dz_exact),
    "disk_value_jump_error": abs(value_jump - value_formula),
    "disk_same_normal_jump_error": abs(normal_jump - normal_formula),
    "wall_pole_required_modulus_ratio": math.exp(2 * k * a),
    "wall_pole_moduli_unequal": math.exp(2 * k * a) > 1,
    "source_axial": source_axial,
}
print(json.dumps(checks, indent=2))
Path(__file__).with_name("COMPUTATION_ACTUAL.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
