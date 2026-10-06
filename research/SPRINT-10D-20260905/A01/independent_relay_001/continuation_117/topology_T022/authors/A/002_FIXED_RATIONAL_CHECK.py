"""Two fixed scalar checks for the complete actual seed-tail estimate.

No Bessel evaluation, scattering solve, parameter scan, truncation solve,
optimization or numerical continuation. All arithmetic is exact Fraction.
The analytic infinite-tail premises are separately identified in A003.
"""
from fractions import Fraction as F
import json
from pathlib import Path

def odd_df(n):
    p = 1
    for j in range(1, 2*n, 2):
        p *= j
    return p

def data(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator),
            "integer_floor": x.numerator // x.denominator}

checks = {}
checks["Bessel_lower_gt_three_fifths"] = 1-F(49,134) > F(3,5)
checks["two_degree_ratio_lt_one_over_88"] = F(49,65*67) < F(1,88)
checks["P3_tail_geometric_sum_lt_one_over_87"] = sum(F(1,88)**k for k in (1,2,3)) < F(1,87)
checks["S_lower_gt_half_M0"] = F(3,5)-F(16,5*87) > F(1,2)
checks["inner_source_error_lt_10m40"] = 12*F(1,8)**65 < F(1,10**40)
checks["phase_pair_one_gt_point07"] = F(1,100)/2 > F(7,100)**2
alpha_relative = F(21,100)*F(343,65*67*69)/(8*F(5,16))
K_relative = F(1,10**40)*(F(21,100)*F(343,65*67*69)/(8*F(5,16)) + F(1,5)*(1+F(16,5*87)))
checks["row_error_lt_point001"] = alpha_relative+K_relative < F(1,1000)
checks["retained_load_gt_point03"] = F(7,200)-F(1,1000) > F(3,100)
d_ratio = 1+F(21,800)*F(105,1000)**3 + F(1,10**18)*(1+F(21,800)*F(105,1000)**3)
checks["actual_denominator_ratio_lt_1point01"] = d_ratio < F(101,100)
checks["load_divisor_gt_quarter"] = F(3,100)/(F(1,10)*F(101,100)) > F(1,4)
rows = {}
for n in (32,33):
    bound = F(125,6552)*F(69,10)**n*F(1000,101)**(n+1)/odd_df(n)
    rows[str(n)] = data(bound)
    checks[f"row_{n}_bound_gt_10power12"] = bound > 10**12
result = {"kind":"exact_fixed_rational_arithmetic_only", "checks":checks,
          "alpha_relative":data(alpha_relative), "K_relative":data(K_relative),
          "denominator_ratio_bound":data(d_ratio), "lower_bounds":rows,
          "all_checks":all(checks.values()), "new_service_acceptance":False}
output = Path(__file__).with_name("002_FIXED_RATIONAL_CHECK_RESULT.json")
if output.exists():
    raise SystemExit("append-only output already exists")
output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
if not result["all_checks"]:
    raise SystemExit(1)
