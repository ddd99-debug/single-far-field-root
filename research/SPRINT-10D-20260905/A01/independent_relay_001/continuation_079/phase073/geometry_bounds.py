from fractions import Fraction as F
import json
Z=10**12
eps=F(30,Z); eta_geom=F(1200,Z); eta_ball=F(1201,Z)
eta_budget=F(1,1000)-eta_geom
checks={
"metric_error_lt_half":eps<F(1,2),
"capacitary_center_error_lt_1e_3":1296*eps<eta_budget**2,
"ball_center_error_lt_1e_8":eta_ball<F(1,10**8),
"homothety_displacement_lt_1e_8":F(56,Z)<F(1,10**8),
"translation_centroid_gap_gt_19_100":F(998,1000)-F(4,5)-4*eta_ball>F(19,100),
"exclusive_radius_lower_gt_1_5":F(Z*Z,4)/((F(Z+8))**2-F(1,16))>F(1,5),
"capacity_ratio_lambda_gt_999_1000":1-F(4,Z)>F(999,1000),
}
assert all(checks.values())
print(json.dumps({"arithmetic":"exact rational comparisons only; no scattering solve", "Z":Z,"checks":checks},indent=2))
