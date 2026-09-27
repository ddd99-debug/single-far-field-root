"""Exact symbolic hostile test. Auxiliary Helmholtz modes; no scattering claim."""
import json
import sympy as s

r, k, z = s.symbols('r k z', positive=True, real=True)
f = (s.sin(k*r) - k*r*s.cos(k*r)) / r**3
radial = s.simplify(s.diff(f, r, 2) + 4*s.diff(f, r)/r + k**2*f)
g = s.Function('g')(z)
p = s.exp(s.I*k*z)
gauge = s.simplify(s.diff(g/p,z,2) + 2*s.I*k*s.diff(g/p,z) - (s.diff(g,z,2)+k**2*g)/p)
one_d = s.exp(-s.I*k*z)*s.sin(k*z)
one_d_residual = s.simplify(s.diff(one_d,z,2)+2*s.I*k*s.diff(one_d,z))
one_d_endpoints = [s.simplify(one_d.subs(z, n*s.pi/k)) for n in (1,2)]
out = {
  'radial_l1_helmholtz_residual': str(radial),
  'gauge_conjugacy_residual': str(gauge),
  'one_dimensional_gauged_residual': str(one_d_residual),
  'one_dimensional_exact_endpoint_values': [str(t) for t in one_d_endpoints],
  'classification': 'exact symbolic auxiliary test, not an admissible same-data pair',
}
assert radial == 0 and gauge == 0 and one_d_residual == 0
assert all(v == 0 for v in one_d_endpoints)
print(json.dumps(out, indent=2))
