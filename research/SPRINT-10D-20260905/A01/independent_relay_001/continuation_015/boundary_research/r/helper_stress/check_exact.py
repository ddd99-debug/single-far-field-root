"""Exact arithmetic sanity checks for proved angular/formal identities.

Uses only the installed Python standard library. It is not a numerical
certificate, an exact physical equal-data computation, or a proof verifier.
The full analytic arguments are in PROOF.md.
"""
from fractions import Fraction
from math import factorial
import json


def double_factorial(n):
    answer = 1
    while n > 0:
        answer *= n
        n -= 2
    return answer


def sphere_mean(exponents):
    """Integral of theta^exponents divided by 4 pi, in dimension three."""
    if any(n % 2 for n in exponents):
        return Fraction(0)
    numerator = 1
    for n in exponents:
        numerator *= double_factorial(n - 1)
    return Fraction(numerator, double_factorial(sum(exponents) + 1))


radial_vector = []
complex_vector = []
for j in range(3):
    e = [0, 0, 0]
    e[j] = 1
    radial_vector.append(sphere_mean(e))
    ez = e.copy()
    ez[2] += 2
    complex_vector.append(sphere_mean(e) - sphere_mean(ez))
assert radial_vector == [0, 0, 0]
assert complex_vector == [0, 0, 0]
complex_scalar = sphere_mean([0, 0, 0]) - sphere_mean([0, 0, 2])
assert complex_scalar == Fraction(2, 3)

# Verify formal Taylor coefficients of integral_{-1}^1 t exp(s t) dt
# and 2(s cosh s-sinh s)/s^2. The proof treats all coefficients at once.
coefficients = []
for n in range(12):
    integral_coefficient = Fraction(2, (n + 2) * factorial(n)) if n % 2 else Fraction(0)
    m = n + 2
    hyperbolic_coefficient = (
        2 * (Fraction(1, factorial(m - 1)) - Fraction(1, factorial(m)))
        if m % 2 else Fraction(0)
    )
    assert integral_coefficient == hyperbolic_coefficient
    coefficients.append(str(integral_coefficient))

print(json.dumps({
    "kind": "exact rational sanity checks, not proof verification",
    "radial_stress_vector_over_4pi": [str(x) for x in radial_vector],
    "complex_stress_vector_over_4pi_a2_k2_cos2rho": [str(x) for x in complex_vector],
    "complex_total_boundary_energy_over_4pi_a2_k2_cos2rho": str(complex_scalar),
    "exponential_ball_integral_coefficients_n0_through_n11": coefficients,
    "assertions": "passed",
}, indent=2))
