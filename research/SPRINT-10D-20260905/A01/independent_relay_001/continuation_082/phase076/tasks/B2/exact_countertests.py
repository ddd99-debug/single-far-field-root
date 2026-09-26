"""Exact supplementary tests for B2. Standard library only; no numerical solver."""
from fractions import Fraction
from itertools import product
import json


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def sine_product_modes(freqs, loading):
    out = {}
    for signs in product((-1, 1), repeat=3):
        c = loading
        for s in signs:
            c = mul(c, (Fraction(0), Fraction(-s, 2)))
        n = tuple(s * f for s, f in zip(signs, freqs))
        out[n] = c
    return out


real_modes = sine_product_modes((1, 1, 2), (Fraction(1), Fraction(0)))
imag_modes = sine_product_modes((2, 1, 1), (Fraction(0), Fraction(1)))
assert set(real_modes).isdisjoint(imag_modes)
modes = dict(real_modes)
modes.update(imag_modes)
assert len(modes) == 16
records = []
for n, c in sorted(modes.items()):
    sq = sum(j * j for j in n)
    residual = tuple((6 - sq) * part for part in c)
    assert residual == (0, 0)
    records.append({"wavevector": n, "squared_length": sq,
                    "coefficient_real": str(c[0]), "coefficient_imag": str(c[1]),
                    "helmholtz_residual": list(map(str, residual))})

# Exact transverse real Jacobian of [Re u, Im u] at (pi/2,pi/2,pi/2),
# with variables (x,z): d_x Re=0, d_z Re=-2, d_x Im=-2, d_z Im=0.
jac = ((0, -2), (-2, 0))
det = jac[0][0] * jac[1][1] - jac[0][1] * jac[1][0]
assert det == -4

# Two unit-sphere normals at their intersection circle for centers +/-1/2 e1.
# x1=0, x2^2+x3^2=3/4. No irrational representative is needed.
center_offset = Fraction(1, 2)
transverse_squared = Fraction(3, 4)
norm_squared = center_offset**2 + transverse_squared
normal_dot = -center_offset**2 + transverse_squared
assert norm_squared == 1
assert normal_dot == Fraction(1, 2)
assert normal_dot**2 < norm_squared**2

report = {
    "scope": "AUXILIARY entire Helmholtz field; not original physical scattering",
    "mode_count": len(modes), "all_exact_Helmholtz_residuals_zero": True,
    "modes": records, "core_real_jacobian": jac,
    "core_jacobian_determinant": det,
    "ball_unit_normal_squared": str(norm_squared),
    "ball_normal_dot": str(normal_dot),
    "ball_normals_not_parallel": True,
    "not_checked_by_this_script": [
        "Global-component topology and nonexistence of a compact C1 zero surface: analytic proof in PROOF.md",
        "No actual plane-wave obstacle pair is constructed",
        "No certificate of physical realizability is claimed"
    ]
}
print(json.dumps(report, indent=2))
