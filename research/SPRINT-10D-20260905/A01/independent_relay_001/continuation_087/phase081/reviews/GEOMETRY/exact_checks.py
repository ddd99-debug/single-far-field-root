"""Exact algebra only. No floating point, external package, or model call.

The monomial (a,b) denotes t**a r**b with t=ik. Laurent r powers are
allowed. This checks the radial Helmholtz operator using k**2=-t**2.
The zero set and C-infinity geometry proofs are in GEOMETRY_TESTS.md.
"""
import json


def add(*terms):
    out = {}
    for poly in terms:
        for key, value in poly.items():
            out[key] = out.get(key, 0) + value
    return {key: value for key, value in out.items() if value}


def scale_shift(poly, coefficient=1, dt=0, dr=0):
    return {(a + dt, b + dr): coefficient * c
            for (a, b), c in poly.items() if coefficient * c}


def dr(poly):
    return {(a, b - 1): b * c for (a, b), c in poly.items() if b * c}


def conjugated_radial_derivative(poly):
    # exp(-tr) d_r(exp(tr) poly) = d_r poly + t poly.
    return add(dr(poly), scale_shift(poly, dt=1))


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0]]


f = {(0, -1): 1}
first = conjugated_radial_derivative(f)
second = conjugated_radial_derivative(first)
helmholtz = add(second, scale_shift(first, coefficient=2, dr=-1),
                scale_shift(f, coefficient=-1, dt=2))
assert helmholtz == {}, helmholtz

sommerfeld = add(first, scale_shift(f, coefficient=-1, dt=1))
assert sommerfeld == {(0, -2): -1}, sommerfeld

# G2: at a zero circle choose an orthonormal basis with e_r=(1,0,0),
# d=(0,0,1). Divide both gradients by the nonzero original k.
normal_a = [1, 0, 0]
normal_b = [-1, 0, 1]
cross_value = cross(normal_a, normal_b)
assert cross_value == [0, -1, 0]
assert sum(c * c for c in cross_value) == 1

# G4 derivative at t_n: positive factor times -(-1)^n. The parity
# expression is exact. The proof, not this finite display, covers all n.
derivative_signs = [-((-1) ** n) for n in range(1, 13)]
assert derivative_signs == [1, -1] * 6

result = {
    'arithmetic': 'exact integer Laurent-polynomial algebra; no floats',
    'radial_helmholtz_remainder': helmholtz,
    'sommerfeld_remainder_after_factoring_exp_ikr': '-1/r^2',
    'G2_cross_product_after_dividing_by_k_squared': cross_value,
    'G2_cross_product_norm_squared_after_dividing_by_k_fourth': 1,
    'G4_nonzero_derivative_signs_n_1_to_12': derivative_signs,
    'global_zero_set_proof': 'GEOMETRY_TESTS.md, G2',
    'infinite_intersection_proof': 'GEOMETRY_TESTS.md, G4',
    'terminal_effect': 'None: geometric/source hostile tests, original UNRESOLVED'
}
print(json.dumps(result, indent=2))
