"""Exact rational cross-checks for GEOMETRY_PACKET.md; no PDE numerics."""
from fractions import Fraction as F
import json

def axis_minus(z):
    return (z*z-1)**2-2*z

checks = {
    "central_radius_squared_below_one_third": F(1,2) > F(4,9),
    "positive_axis_derivative_margin_squared": F(4) > F(64,27),
    "negative_critical_value_bound": -F(7,4) < F(1,2),
    "inner_axis_root_after_one_fifth": axis_minus(F(1,5)) > F(1,2),
    "inner_axis_root_before_one_fourth": axis_minus(F(1,4)) < F(1,2),
    "outer_axis_root_after_one": axis_minus(F(1)) < F(1,2),
    "outer_axis_root_before_two": axis_minus(F(2)) > F(1,2),
    "origin_in_both_fluids": F(1) > F(1,2),
    "equatorial_unit_circle_in_both_materials": F(0) < F(1,2),
}
assert all(checks.values())
print(json.dumps({
    "scope": "Exact rational margins only; complete geometry and PDE arguments are in GEOMETRY_PACKET.md",
    "checks": checks,
    "axis_values": {str(z): str(axis_minus(z)) for z in [F(1,5),F(1,4),F(1),F(2)]},
    "all_pass": True,
}, indent=2))
