"""Exact algebra checks for the scoped radial tangent obstruction; no PDE numerics."""
from fractions import Fraction
from pathlib import Path
import json

pi_upper = Fraction(22, 7)
shell_threshold_upper = Fraction(9, 4) * pi_upper**2
assert shell_threshold_upper < 30

def ipow(n):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[n % 4]

coeffs = []
for ell in range(5, 25):
    # ka=pi/2: C_l=(2l+1)*i^(l+1); t_l=-Im(C_l).
    t = -(2*ell+1)*ipow(ell+1)[1]
    assert t == 0 if ell % 2 else abs(t) == 2*ell+1
    coeffs.append({"ell": ell, "t_l": t,
                   "farfield_norm_term_without_4pi_over_k2":
                       str(Fraction(t*t, 2*ell+1))})

sums = []
for upper_m in (3, 10, 100, 1000):
    direct = sum(4*m+1 for m in range(3, upper_m+1))
    formula = 2*upper_m**2+3*upper_m-14
    assert direct == formula
    sums.append({"highest_even_degree": 2*upper_m,
                 "exact_partial_sum": direct})

result = {
    "scope": "exact rational and Gaussian-integer algebra only; not an original-plane pair",
    "shell_high_degree_bound": {
        "kb_squared_upper_using_pi_lt_22_over_7": str(shell_threshold_upper),
        "ell_5_times_ell_5_plus_1": 30,
        "all_ell_ge_5_nonresonant": shell_threshold_upper < 30},
    "coefficients": coeffs,
    "divergent_subsequence_partial_sums": sums,
    "identity": "sum_{m=3}^M (4m+1)=2M^2+3M-14 -> infinity"
}
target = Path(__file__).with_name("exact_tangent_checks.json")
target.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, indent=2))
