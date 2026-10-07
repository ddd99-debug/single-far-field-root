"""Exact algebra audit of the leading full small-ball pressure coefficient.

This does not solve the PDE, validate the Green kernel, or test far-field equality.
It uses the proved expansion sigma = u + a(c + 3 g dot omega) + O_L2(a²).
All output coefficients are exact rational multiples of 4*pi.
"""
from fractions import Fraction
from math import prod
import json

def odd_double_factorial(n):
    if n <= 0:
        return 1
    return prod(range(1, n + 1, 2))

def sphere_average_monomial(exponents):
    """Normalized area average over S² of omega_1^e1 omega_2^e2 omega_3^e3."""
    if any(e % 2 for e in exponents):
        return Fraction(0)
    return Fraction(
        prod(odd_double_factorial(e - 1) for e in exponents),
        odd_double_factorial(sum(exponents) + 1),
    )

# The coefficient of a in |sigma|² is
# 2 Re(conj(u)c) + 6 sum_j Re(conj(u)g_j) omega_j.
# Multiply by omega_i and integrate with normalized area.
rows = []
for i in range(3):
    constant_exp = [0, 0, 0]
    constant_exp[i] = 1
    constant_coefficient = 2 * sphere_average_monomial(constant_exp)
    matrix_row = []
    for j in range(3):
        exp = [0, 0, 0]
        exp[i] += 1
        exp[j] += 1
        matrix_row.append(6 * sphere_average_monomial(exp))
    assert constant_coefficient == 0
    assert matrix_row == [Fraction(2 if i == j else 0) for j in range(3)]
    rows.append([str(v) for v in matrix_row])

# Unit-sphere Newton single-layer eigenvalues for l=0 and l=1.
single_layer_eigenvalues = {l: Fraction(1, 2*l + 1) for l in (0, 1)}
assert single_layer_eigenvalues[0] == 1
assert single_layer_eigenvalues[1] == Fraction(1, 3)

# For normal e3 and |q|² = Q, the physical wall tensor is Q diag(-1,-1,+1).
wall_eigenvalue_multipliers = [-1, -1, 1]
assert sum(wall_eigenvalue_multipliers) == -1

print(json.dumps({
    "status": "EXACT_ALGEBRA_CHECK_PASSED",
    "scope": "spherical moments and leading pressure coefficient only",
    "normalization": "sphere averages divide actual integrals by 4*pi",
    "coefficient_matrix_of_a_Re_conj_u_g": rows,
    "leading_pressure": "8*pi*a*Re(conj(u)*g) = 4*pi*a*grad(|U0(z)|^2)",
    "constant_correction_contribution_at_order_a": "0 exactly",
    "newton_single_layer_eigenvalues": {str(k): str(v) for k, v in single_layer_eigenvalues.items()},
    "wall_stress_eigenvalue_multipliers": wall_eigenvalue_multipliers,
    "pde_verification": "NOT_PERFORMED",
    "farfield_equality": "NOT_ASSERTED",
    "float_arithmetic": "NONE",
}, indent=2))

