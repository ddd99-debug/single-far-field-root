"""Exact rational checks for the displayed stress calculation; stdlib only."""
from fractions import Fraction as Q
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def integ(poly):
    return sum((Q(2, n + 1) * c for n, c in poly.items() if n % 2 == 0), Q(0))

# Polynomial coefficients of A'B', AB, AB'/r, BA'/r in the
# epsilon coefficient of (T nu).e3; AB/r^2 is kept separately.
integrals = {
    "Aprime_Bprime": integ({2: Q(1), 4: Q(-1)}),
    "A_B": integ({2: Q(1), 4: Q(-1)}),
    "A_B_over_r_squared": integ({4: Q(-2)}),
    "A_Bprime_over_r": integ({2: Q(-1), 4: Q(1)}),
    "B_Aprime_over_r": integ({0: Q(1), 2: Q(-3), 4: Q(2)}),
}
expected = {
    "Aprime_Bprime": Q(4, 15), "A_B": Q(4, 15),
    "A_B_over_r_squared": Q(-4, 5),
    "A_Bprime_over_r": Q(-4, 15),
    "B_Aprime_over_r": Q(4, 5),
}
assert integrals == expected

# Expand E=r^2(A'B'+AB)-3AB-rAB'+3rBA' after
# A'=y0-2A/r and B'=j1-3B/r. Monomials are labels.
terms = {}
def add(label, coeff):
    terms[label] = terms.get(label, Q(0)) + Q(coeff)

for label, coeff in [
    ("r2_y0_j1", 1), ("r_y0_B", -3),
    ("r_A_j1", -2), ("A_B", 6), ("r2_A_B", 1),
    ("A_B", -3), ("r_A_j1", -1), ("A_B", 3),
    ("r_y0_B", 3), ("A_B", -6),
]:
    add(label, coeff)
terms = {key: value for key, value in terms.items() if value}
assert terms == {"r2_y0_j1": Q(1), "r_A_j1": Q(-3), "r2_A_B": Q(1)}

# Replace B=3j1/r-j0.
del terms["r2_A_B"]
terms["r_A_j1"] += 3
terms["r2_A_j0"] = Q(-1)
terms = {key: value for key, value in terms.items() if value}
assert terms == {"r2_y0_j1": Q(1), "r2_A_j0": Q(-1)}

report = {
    "arithmetic": "fractions.Fraction; exact rational arithmetic",
    "angular_integrals": {key: str(value) for key, value in integrals.items()},
    "recurrence_reduction": {key: str(value) for key, value in terms.items()},
    "remaining_elementary_identity": "r^2(y0*j1-y1*j0)=cos(r)^2+sin(r)^2=1",
    "sphere_resultant": "(8*pi*epsilon/15)*e3",
    "all_assertions_passed": True,
    "scope": "Algebra audit only; no numerical eigenvalue, wave-field, or original-target certificate.",
}
payload = json.dumps(report, indent=2, ensure_ascii=False)
(ROOT / "exact_stress_algebra_raw.json").write_text(payload + "\n", encoding="utf-8")
print(payload)
