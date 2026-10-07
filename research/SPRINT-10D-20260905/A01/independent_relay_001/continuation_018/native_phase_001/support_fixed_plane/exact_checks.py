"""Exact arithmetic checks for the fixed-plane hostile tests.

No numerical PDE or obstacle counterpair is claimed. The formulas being checked
are derived in RESULT.md. This script uses only the installed Python standard
library and never imports or installs a package.
"""
from fractions import Fraction
from math import factorial
import json
from pathlib import Path


def flux_ratio(m: int, kh: Fraction) -> Fraction:
    assert m >= 1 and kh > 0
    return (2 * kh) ** (2 * m + 1) / factorial(2 * m + 1)


rows = []
for m in [1, 2, 3, 4, 5, 10, 20]:
    # k=h=1. Suppress the common positive factor 1/(8*pi).
    propagating = Fraction(1, 2 * m + 1)
    evanescent = Fraction(factorial(2 * m), 2 ** (2 * m + 1))
    ratio = propagating / evanescent
    assert ratio == flux_ratio(m, Fraction(1))
    if m > 1:
        assert ratio / flux_ratio(m - 1, Fraction(1)) == Fraction(4, (2 * m) * (2 * m + 1))
    rows.append({"m": m, "8pi_P": str(propagating), "8pi_E": str(evanescent), "P_over_E": str(ratio)})

for kh in [Fraction(1, 3), Fraction(1), Fraction(7, 2)]:
    for m in range(1, 30):
        assert flux_ratio(m + 1, kh) / flux_ratio(m, kh) == (2 * kh) ** 2 / ((2 * m + 2) * (2 * m + 3))

result = {"arithmetic": "exact rational", "claim_scope": "compact-source flux, not physical obstacle nonuniqueness", "rows": rows, "recurrence_checks": 87, "all_assertions_passed": True}
path = Path(__file__).with_name("exact_checks_output.json")
path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
