"""Exact auxiliary Helmholtz test; not a physical scattering field."""
import json
import sympy as s

x, y, z = s.symbols('x y z', real=True)
k = s.symbols('k', positive=True)
variables = (x, y, z)
u = s.sin(k*z)
v = s.cos(k*x) - s.cos(k*y)
L = lambda w: s.simplify(sum(s.diff(w, q, 2) for q in variables) + k*k*w)
zero = {x: 0, y: 0, z: 0}
jac = s.Matrix([[s.diff(w,q) for q in variables] for w in (u,v)])
factor = -2*s.sin(k*(x+y)/2)*s.sin(k*(x-y)/2)
out = {
    'scope': 'exact auxiliary entire Helmholtz field, not physical incidence',
    'real_helmholtz_residual': str(L(u)),
    'imag_helmholtz_residual': str(L(v)),
    'value_at_origin': [str(w.subs(zero)) for w in (u,v)],
    'jacobian_at_origin': str(jac.subs(zero)),
    'rank_at_origin': jac.subs(zero).rank(),
    'q_at_origin': str(s.diff(u+s.I*v,z).subs(zero)),
    'normal_elimination': 'Re F=0 implies z=0 for |k z|<pi/2',
    'remaining_residual': str(v),
    'factorization_check': str(s.trigsimp(s.expand_trig(v-factor))),
    'remaining_hessian_at_origin': str(s.hessian(v,(x,y)).subs(zero)),
    'nearby_common_zeros': 'z=0 and x=y or x=-y; no two-dimensional zero patch',
}
assert out['real_helmholtz_residual'] == '0'
assert out['imag_helmholtz_residual'] == '0'
assert out['rank_at_origin'] == 1
assert out['factorization_check'] == '0'
print(json.dumps(out, indent=2))
