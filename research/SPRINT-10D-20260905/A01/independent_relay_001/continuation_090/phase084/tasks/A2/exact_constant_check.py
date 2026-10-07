"""Exact rational hostile check of the uniform coefficient constants.
No scattering solve; standard-library Fractions only.
All files are confined to this script's A2 directory.
"""
from fractions import Fraction as F
from pathlib import Path
import json
root = Path(__file__).resolve().parent
bounds = {
    "singular_min": F(3, 4),
    "singular_max": F(5, 4),
    "det_min": F(3, 4)**3,
    "det_max": F(5, 4)**3,
    "A_eigen_min": F(3, 4)**3 * F(4, 5)**2,
    "A_eigen_max": F(5, 4)**3 * F(4, 3)**2,
    "surface_J_min": F(3, 4)**2,
    "surface_J_max": F(5, 4)**2,
    "det_derivative_bound": 3 * F(5, 4)**3 * F(4, 3),
    "inverse_derivative_bound": F(4, 3)**2,
}
bounds["A_derivative_bound"] = (
    bounds["det_derivative_bound"] * F(4, 3)**2
    + bounds["det_max"] * 2 * F(4, 3) * bounds["inverse_derivative_bound"]
)
checks = {
    "ellipticity_lower_at_least_one_quarter": bounds["A_eigen_min"] >= F(1, 4),
    "ellipticity_upper_at_most_four": bounds["A_eigen_max"] <= 4,
    "det_difference_constant_eight_sufficient": bounds["det_derivative_bound"] <= 8,
    "A_difference_constant_32_sufficient": bounds["A_derivative_bound"] <= 32,
    "J_lower_9_over_16": bounds["surface_J_min"] == F(9, 16),
    "J_upper_25_over_16": bounds["surface_J_max"] == F(25, 16),
}
out = {"scope": "exact rational inequalities supporting Section2 only; no PDE or scattering computation",
       "bounds": {k: str(v) for k, v in bounds.items()}, "checks": checks}
(root / "EXACT_CONSTANT_CHECK.json").write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
print(json.dumps(out, indent=2))
assert all(checks.values())

