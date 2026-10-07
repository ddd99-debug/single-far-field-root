"""Exact consequence of existing certified b data; no new PDE computation.

For A=Delta_b'(0), ||Delta0+t*A||^2-||Delta0||^2
=t*J'(0)+t^2*||A||^2 > t*(-19+(207/25)^2*t).
The bracket is positive for every t>=3/10. This concerns the complete linear
prediction only, and makes no nonlinear interior-path exclusion.
"""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json

p=Path(__file__).resolve().parents[3]/"tasks"/"A1"/"focus_departure"/"ACTUAL_REPAIR_BOUNDS.json"
raw=p.read_bytes();data=json.loads(raw.decode("utf-8-sig"))
interval=lambda r:(F(int(r["lo_num"]),2**int(r["denominator_power_two"])),F(int(r["hi_num"]),2**int(r["denominator_power_two"])))
derivative=interval(data["actual"]["derivative_norm"])
jprime=interval(data["actual"]["J_prime"])
endpoint=interval(data["actual"]["endpoint_norm"])
linear=interval(data["actual"]["linear_norm"])
slope_norm=F(207,25)
threshold=F(3,10)
margin=threshold*slope_norm*slope_norm-19
checks={
    "actual_derivative_norm_gt_207_over_25":derivative[0]>slope_norm,
    "actual_Jprime_gt_minus19":jprime[0]>-19,
    "threshold_bracket_margin_is_9797_over_6250":margin==F(9797,6250),
    "threshold_bracket_margin_positive":margin>0,
    "bracket_slope_positive":slope_norm*slope_norm>0,
    "actual_endpoint_below_full_linear_prediction":endpoint[1]<linear[0],
}
result={"scope":__doc__,"input_path":str(p),"input_sha256":hashlib.sha256(raw).hexdigest(),"threshold":str(threshold),"squared_derivative_lower_bound":str(slope_norm*slope_norm),"threshold_bracket_margin":str(margin),"checks":checks}
print(json.dumps(result,indent=2))
assert all(checks.values())
