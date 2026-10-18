"""Exact rational checks for the single explicit geometry in derivation021."""
from fractions import Fraction as Q
import json

r, a = Q(1, 2), Q(49, 100)
g = lambda x: x**4 + x**2
d = 1 - g(r) - 2*g(a)
c2 = 6*(r*r-a*a)
F = lambda x: Q(3, 2)*x**4 + 2*x**3 + c2*x*x + Q(3, 2)*x-d
checks = {
    "d_exact": d == Q(4600199, 50000000),
    "c2_exact": c2 == Q(297, 5000),
    "d_bounds": Q(9, 100) < d < Q(1, 10),
    "small_root_sign": F(Q(1, 16)) > 0,
    "negative_root_left_sign": F(Q(-2)) > 0,
    "negative_root_right_sign": F(Q(-3, 2)) < 0,
    "F_minus_one_negative": F(Q(-1)) < 0,
    "remainder_bound": Q(3, 3200)+Q(1, 128)+Q(1, 2048) == Q(473, 51200) < Q(1, 100),
    "root_homotopy_margin": Q(11, 100) < Q(3, 16),
    "positive_root_real_margin": Q(43, 3025) > Q(1, 100),
    "A_norm_lower_bound": r*r+2*a*a > Q(16, 25),
    "noncharacteristic_margin": Q(783, 640)**2 > Q(27, 32)**2,
    "other_roots_positive_real": -Q(4, 3)-Q(1, 16)+Q(3, 2) == Q(5, 48) > 0,
    "cube_strict_K_margin": 3*g(r)-1 == -Q(1, 16),
}
assert all(checks.values()), checks
print(json.dumps({"arithmetic": "exact fractions; no numerical roots", "checks": checks,
                  "values": {"d": str(d), "c2": str(c2),
                             "F_1_16": str(F(Q(1, 16))),
                             "F_minus_2": str(F(Q(-2))),
                             "F_minus_3_2": str(F(Q(-3, 2)))},
                  "claims_verified_by_script": "displayed rational arithmetic only",
                  "T_QN_proved": False}, indent=2))
