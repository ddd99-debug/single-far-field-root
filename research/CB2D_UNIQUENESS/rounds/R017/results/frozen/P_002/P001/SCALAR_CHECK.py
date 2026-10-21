"""Exact scalar audit of the diagnostic's displayed algebra only.

This is NOT a spectral computation, physical forward solve, original-plane
counterpair certificate, independent review, or replay of any earlier program.
Run from the authorized workspace with python -B and retain stdout.
"""
from fractions import Fraction as F
import json

pi_upper = F(22, 7)
lambda_upper = pi_upper ** 2 + F(3, 4)
p3_at_3 = 1 - F(3, 2) + F(9, 12) - F(27, 144)
# Coefficients in increasing powers of y.
derivative = [F(-1, 2), F(1, 6), F(-1, 48)]
negative_square = [F(-24, 48), F(8, 48), F(-1, 48)]
checks = {
    "lambda_upper_lt_12_given_pi_lt_22_over_7": lambda_upper < 12,
    "lambda_upper_exact": str(lambda_upper),
    "margin_to_12_exact": str(12 - lambda_upper),
    "P3_at_3_equals_1_over_16": p3_at_3 == F(1, 16),
    "derivative_equals_minus_y_minus_4_squared_plus_8_over_48": derivative == negative_square,
    "tail_ratio_after_j3_at_y_le_3_at_most_3_over_20": F(3, 4 * 5) == F(3, 20),
    "higher_radial_gap_gt_26_given_pi_gt_3": 3 * (F(3) ** 2) - 1 == 26,
}
assert all(v for v in checks.values() if isinstance(v, bool))
print(json.dumps({
    "status": "AUTHOR_EXACT_SCALAR_CHECK_ONLY",
    "arithmetic": "Python Fraction exact rational arithmetic",
    "premises": ["3 < pi < 22/7", "the variational and ODE proofs are in PERSONAL_DERIVATION.md"],
    "checks": checks,
    "not_claimed": ["numerical spectrum", "two actual far fields", "near-root", "independent verification"]
}, indent=2))
