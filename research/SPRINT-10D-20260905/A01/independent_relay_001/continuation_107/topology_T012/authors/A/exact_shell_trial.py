"""Tiny exact rational audit; no PDE solver, floating point, scan, or optimization.

The analytical trial-function integrals are derived in DERIVATION_001.md.
This script checks only their rational simplification and rectangle bounds.
"""
from fractions import Fraction as Q
import json

denominator = 4 * 12**3
w_min_numerator = 25**2 - 4 * 12**2 * 25
w_max_numerator = 81**2
assert -2 * denominator < w_min_numerator
assert w_max_numerator < 2 * denominator
outer_F_bound = Q(15, 2)**2 + 4
assert outer_F_bound < 64
shear_moment_coefficient = Q(25 + 81, 24**2) + Q(25, 60**2)
assert shear_moment_coefficient == Q(55, 288)
pi2_coefficient = Q(1, 100) + Q(1, 324) + Q(4, 49) * (1 + Q(1, 49) + shear_moment_coefficient / 3)
constant_term = -Q(4, 49) * shear_moment_coefficient * 2
assert constant_term == -Q(55, 1764)
upper_bound_using_pi2_lt_10 = 10 * pi2_coefficient + constant_term
assert upper_bound_using_pi2_lt_10 < 1
result = {
    "role": "A_C107_AUTHOR",
    "method": "exact fractions only; analytical input pi^2 < 10",
    "rectangle": "|X|<5, |Y|<9, 4<|Z-psi|<15/2, separate signs",
    "w_interval_bounds": [str(Q(w_min_numerator, denominator)), str(Q(w_max_numerator, denominator))],
    "outer_F_upper_bound": str(outer_F_bound),
    "rayleigh_pi2_coefficient": str(pi2_coefficient),
    "rayleigh_constant_term": str(constant_term),
    "rayleigh_strict_upper_bound": str(upper_bound_using_pi2_lt_10),
    "strict_margin_below_one": str(1 - upper_bound_using_pi2_lt_10),
    "consequence_given_analytical_trial_proof": "lambda_2(D2 minus closure D1) < displayed bound < 1",
    "not_computed": "spectrum at 1, physical fields, residual, inverse, adjoint witness, nonlinear correction"
}
print(json.dumps(result, indent=2))
