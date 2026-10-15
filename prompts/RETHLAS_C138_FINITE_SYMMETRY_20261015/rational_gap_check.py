"""Exact rational check only; not a PDE, geometry, or spectral certificate."""
from fractions import Fraction as F
import json

eta = F(2, 25)
margin = F(5) - F(2)/(1+eta)**2 - F(40)*eta/(1-eta**2)**2
radial_gap = F(27)/(1+eta)**2 - 5  # Uses pi**2 > 9.
assert margin == F(16955, 385641) and margin > 0
assert radial_gap > 0
print(json.dumps({
    "eta": str(eta),
    "strict_gap_using_pi_squared_lt_10": str(margin),
    "l0_second_level_margin_using_pi_squared_gt_9": str(radial_gap),
    "scope": "Exact rational arithmetic only. No PDE or geometry is verified."
}, ensure_ascii=False, indent=2))
