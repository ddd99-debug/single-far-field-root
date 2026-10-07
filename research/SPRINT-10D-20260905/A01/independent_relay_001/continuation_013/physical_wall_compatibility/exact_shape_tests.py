"""Exact rational checks for the shape/spectral tests; no physical counterpair.
Uses only the installed Python standard library. No numerical eigenvalue
or scattering solve is asserted. Analytic existence arguments are in PROOF.md.
"""
from fractions import Fraction as F
import json

def double_factorial(n):
    v = 1
    while n > 0:
        v *= n
        n -= 2
    return v

def sphere_average(exponents):
    if any(n % 2 for n in exponents):
        return F(0)
    numerator = 1
    for n in exponents:
        numerator *= double_factorial(n - 1)
    return F(numerator, double_factorial(sum(exponents) + 1))

def moment_matrix(poly):
    ans = []
    for i in range(3):
        row = []
        for j in range(3):
            value = F(0)
            for exponents, coefficient in poly.items():
                powers = list(exponents)
                powers[i] += 1
                powers[j] += 1
                value += coefficient * sphere_average(powers)
            row.append(value)
        ans.append(row)
    return ans

cubic = moment_matrix({(1, 1, 1): F(1)})
axisymmetric = moment_matrix({(0, 0, 0): F(-3, 2), (0, 0, 2): F(15, 2)})
assert cubic == [[F(0)] * 3 for _ in range(3)]
assert axisymmetric == [[F(0), F(0), F(0)], [F(0), F(0), F(0)], [F(0), F(0), F(1)]]

a = F(9, 10)
width = 1 - a
thin_parity_gap_lower = 20 - 12 / (a * a)
# pi^2 > 9 is a deliberately weak analytic lower bound.
even_second_radial_gap_lower = 3 * 9 / (width * width) - 20 / (a * a)
odd_second_radial_gap_lower = 3 * 9 / (width * width) + 2 - 12 / (a * a)
assert min(thin_parity_gap_lower, even_second_radial_gap_lower, odd_second_radial_gap_lower) > 0

report = {
    "claim_scope": "Exact spherical moments and thin-annulus comparison constants only",
    "arithmetic": "fractions.Fraction; normalized moments mean (4*pi)^-1 integral on S^2",
    "cubic_velocity_xyz_moment_matrix": cubic,
    "axisymmetric_velocity_(15z2-3)/2_moment_matrix": axisymmetric,
    "annulus_inner_radius": a,
    "even_third_minus_odd_second_lower_bound": thin_parity_gap_lower,
    "even_radial_rank_gap_lower_bound": even_second_radial_gap_lower,
    "odd_radial_rank_gap_lower_bound": odd_second_radial_gap_lower,
    "assertions_passed": True,
    "not_asserted": ["physical full zero wall", "equal far fields", "computed crossing parameter", "original uniqueness"]
}
print(json.dumps(report, default=str, indent=2, sort_keys=True))
