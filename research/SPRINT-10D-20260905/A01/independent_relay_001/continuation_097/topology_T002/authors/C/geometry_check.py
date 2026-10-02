"""Exact rational checks for the C097 Role C finite nonnested geometry.

No scattering approximation, eigenvalue solver, floating-point search, or external
package is used. Run from the generation workspace with the output redirected to
the Role C evidence directory. The analytic PDE proof is separate.
"""
from fractions import Fraction as F
import json

lam = (F(1, 4), F(4), F(4, 9))
squared_points = ((F(4, 5), F(1, 5), F(0)),
                  (F(0), F(5, 32), F(27, 32)))
rows = []
for q in squared_points:
    norm2 = sum(q)
    material_form = sum(l * x for l, x in zip(lam, q))
    normal_norm2 = sum(l*l*x for l, x in zip(lam, q))
    assert norm2 == material_form == 1
    rows.append({"coordinates_squared_over_a_squared": list(map(str, q)),
                 "sphere_form": str(norm2), "ellipsoid_form": str(material_form),
                 "normal_norm_squared_over_a_squared": str(normal_norm2),
                 "cos_normal_angle_squared": str(1 / normal_norm2)})
assert rows[0]["normal_norm_squared_over_a_squared"] == "13/4"
assert rows[1]["normal_norm_squared_over_a_squared"] == "8/3"
assert F(13, 4) - F(8, 3) == F(7, 12)
assert all(l != 1 for l in lam)

# Points on axes witnessing nonnesting, in units a.
assert F(3, 2)**2 > 1 and lam[0] * F(3, 2)**2 < 1
assert F(3, 4)**2 < 1 and lam[1] * F(3, 4)**2 > 1

# The arc's squared-coordinate vector is q*cos(t)^2+r*sin(t)^2.
# Every quadratic form tested is therefore the same convex combination of its
# endpoint values; this checks the complete symbolic formula for every t.
result = {
    "method": "Python standard-library rational arithmetic, no floating point",
    "diagonal_A": list(map(str, lam)),
    "endpoints": rows,
    "entire_arc_sphere_and_ellipsoid_forms": "cos(t)^2+sin(t)^2=1",
    "entire_arc_normal_norm_squared": "(13/4)*cos(t)^2+(8/3)*sin(t)^2",
    "strict_endpoint_gap": "7/12",
    "no_eigenvalue_one": True,
    "nonnesting_witnesses_checked": True,
    "all_assertions_passed": True,
    "scope": "finite rational geometry only; analytic PDE proof is not a numerical claim"
}
print(json.dumps(result, indent=2))
