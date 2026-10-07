"""Exact rational audit of D1's explicit hybrid-quadrature hostile test.
No packages, finite PDE discretization, or floating calculations are used.
The analytic premises and every strict inequality are proved in DERIVATION.md.
"""
from fractions import Fraction as Q
import json
from pathlib import Path

C = Q(256)
assert Q(3) < Q(4)  # the analytic proof uses the classical 3 < pi < 4
radius_lower = Q(9, 4)
radius_upper = Q(5)
numerator_lower = radius_lower / 2 - 1
negative_j0_derivative_lower = numerator_lower / radius_upper**2
assert numerator_lower == Q(1, 8)
assert negative_j0_derivative_lower == Q(1, 200)
radial_derivative_lower = -1 + C * negative_j0_derivative_lower
assert radial_derivative_lower == Q(7, 25) > 0
inner_sign_upper = 1 - C / 6
outer_sign_lower = -1 + C / 10
assert inner_sign_upper < 0 < outer_sign_lower
wall_modulus_lower = C / 5 - 1
assert wall_modulus_lower == Q(251, 5)
old_wall_lower = {str(R): str(C / R - 1) for R in [Q(1), Q(2)]}
assert C > radius_upper
report = {
    "status": "ALL_EXACT_RATIONAL_ASSERTIONS_PASSED",
    "scope": "arithmetic audit only; analytic proof in DERIVATION.md",
    "C": str(C),
    "assumed_elementary_analytic_bound": "3 < pi < 4",
    "minus_j0_prime_lower": str(negative_j0_derivative_lower),
    "f_r_lower": str(radial_derivative_lower),
    "f_at_inner_upper": str(inner_sign_upper),
    "f_at_outer_lower": str(outer_sign_lower),
    "whole_one_phase_wall_modulus_lower": str(wall_modulus_lower),
    "quadrature_wall_modulus_lower": old_wall_lower,
    "original_status": "UNRESOLVED",
    "physical_pair_constructed": False,
}
target = Path(__file__).with_name("exact_bounds.json")
target.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))
