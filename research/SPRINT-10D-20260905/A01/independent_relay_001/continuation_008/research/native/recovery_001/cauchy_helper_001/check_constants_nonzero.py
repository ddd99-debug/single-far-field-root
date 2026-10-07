"""Exact added inequalities for c=1/100; no scattering or nodal computation."""
from fractions import Fraction as F
import json

c = F(1, 100)
value_error = F(1, 100) + c * F(4, 11)
derivative_error = F(1, 100) + c * (F(4, 11) + F(16, 121))
checks = {
    "value_error_exact": value_error == F(3, 220),
    "derivative_error_exact": derivative_error == F(181, 12100),
    "value_error_below_1_over_50": value_error < F(1, 50),
    "derivative_error_below_1_over_50": derivative_error < F(1, 50),
    "endpoint_margin_positive": F(1, 32)-F(1, 50)>0,
    "slope_margin_positive": F(1, 8)-F(1, 50)>0,
}
assert all(checks.values()), checks
print(json.dumps({
    "kind": "exact_rational_algebra_only",
    "c": str(c),
    "value_error_upper": str(value_error),
    "derivative_error_upper": str(derivative_error),
    "endpoint_margin": str(F(1, 32)-F(1, 50)),
    "slope_margin": str(F(1, 8)-F(1, 50)),
    "checks": checks,
}, indent=2))
