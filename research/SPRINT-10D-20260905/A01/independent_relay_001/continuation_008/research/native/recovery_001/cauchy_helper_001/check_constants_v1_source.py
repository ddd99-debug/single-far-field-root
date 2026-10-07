"""Exact rational certificate for the analytic proof's coarse constants.

No obstacle is numerically approximated and no scattering computation is made.
Python standard-library Fraction only; execute with the already installed Python.
"""
from fractions import Fraction as F
import json

N = 128
R = 7
# pi < 22/7 and pi^3 < 32; second partial derivative sums on |y| <= 7.
pi_cube_upper = F(32)
value_derivative_sum = 2 * R**2 + 4 * R + 1
radial_derivative_sum = 2 * R**2 + 8 * R + 5
value_error_upper = pi_cube_upper * value_derivative_sum / (48 * N**2)
radial_error_upper = pi_cube_upper * radial_derivative_sum / (48 * N**2)
endpoint_lower = F(95, 2688)
radial_slope_lower = (F(31, 32) - F(1, 11)) / 7
checks = {
    "pi_cube_upper_valid_from_22_over_7": F(22, 7)**3 < 32,
    "outer_radius_below_7": 2 * F(22, 7) + F(1, 4) < 7,
    "value_error_below_1_over_100": value_error_upper < F(1, 100),
    "radial_error_below_1_over_100": radial_error_upper < F(1, 100),
    "endpoint_lower_exceeds_1_over_32": endpoint_lower > F(1, 32),
    "radial_slope_lower_exceeds_1_over_8": radial_slope_lower > F(1, 8),
    "perturbed_endpoint_margin_positive": F(1, 32)-F(1, 100) > 0,
    "perturbed_radial_slope_margin_positive": F(1, 8)-F(1, 100) > 0,
}
assert all(checks.values()), checks
print(json.dumps({
    "kind": "exact_rational_algebra_only",
    "N": N,
    "distinct_nodes": 2*N*N,
    "value_second_partial_sum": value_derivative_sum,
    "radial_second_partial_sum": radial_derivative_sum,
    "value_error_upper": str(value_error_upper),
    "radial_error_upper": str(radial_error_upper),
    "endpoint_lower": str(endpoint_lower),
    "radial_slope_lower": str(radial_slope_lower),
    "checks": checks,
}, indent=2))
