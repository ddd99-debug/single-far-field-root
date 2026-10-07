"""Exact symbolic PHYSICS hostile tests; no numerical scattering claim.

Run with the existing permitted Python interpreter.  SymPy, if unavailable,
must not be installed for this test.  Formulas are proved in HOSTILE_TESTS.md.
"""
import json
import sympy as s

k, r, a = s.symbols("k r a", positive=True, real=True)
radius = s.pi / k
layer_out = a * s.exp(s.I * k * r) * s.sin(k * a) / (k * r)
layer_in = a * s.exp(s.I * k * a) * s.sin(k * r) / (k * r)
resonant_out = s.simplify(layer_out.subs(a, radius))
resonant_in = s.simplify(layer_in.subs(a, radius))
laplace_radial = s.diff(resonant_in, r, 2) + 2 * s.diff(resonant_in, r) / r
checks = {
    "exterior_layer_identically_zero": resonant_out,
    "interior_layer": resonant_in,
    "interior_center_value": s.limit(resonant_in, r, 0),
    "interior_helmholtz_residual": s.simplify(laplace_radial + k**2 * resonant_in),
    "boundary_value": s.simplify(resonant_in.subs(r, radius)),
    "interior_normal_derivative": s.simplify(s.diff(resonant_in, r).subs(r, radius)),
    "exterior_normal_derivative": s.diff(resonant_out, r),
    "all_direction_plane_wave_moment": s.simplify((4*s.pi*a**2*s.sin(k*a)/(k*a)).subs(a, radius)),
    "surface_source_mass": 4*s.pi*radius**2,
    "compact_cutoff_test_pairing": s.simplify(4*s.pi*k**2*s.integrate(-resonant_in*r**2, (r, 0, radius))),
}
assert checks["exterior_layer_identically_zero"] == 0
assert checks["interior_helmholtz_residual"] == 0
assert checks["boundary_value"] == 0
assert checks["interior_normal_derivative"] == 1
assert checks["exterior_normal_derivative"] == 0
assert checks["all_direction_plane_wave_moment"] == 0
assert s.simplify(checks["compact_cutoff_test_pairing"] - checks["surface_source_mass"]) == 0
assert checks["interior_center_value"] == -radius
print(json.dumps({
    "arithmetic": "exact symbolic; no floating point",
    "sympy_version": s.__version__,
    "scope": "resonant single-layer representation alias and nonradiating surface-source hostile tests; not a physical same-data pair",
    "checks": {name: s.sstr(value) for name, value in checks.items()},
    "status": "ALL_EXACT_ASSERTIONS_PASSED",
}, indent=2))
