"""Exact hostile tests. No floating-point certificate and no finite-mode physical surrogate."""
import json
from pathlib import Path
import sympy as s

out = Path(__file__).resolve().parent
r, k, z = s.symbols('r k z', positive=True)
I = s.I
j0 = s.sin(z)/z
y0 = -s.cos(z)/z
j1 = s.sin(z)/z**2-s.cos(z)/z
y1 = -s.cos(z)/z**2-s.sin(z)/z
h0, h1 = j0+I*y0, j1+I*y1
checks = {}
def check(name, expression):
    reduced = s.simplify(s.expand_complex(expression))
    assert reduced == 0, (name, reduced)
    checks[name] = str(reduced)

for n,j,h in [(0,j0,h0),(1,j1,h1)]:
    check(f'wronskian_l{n}', j*s.diff(h,z)-s.diff(j,z)*h-I/z**2)

# The actual legal ball B_(pi/k) has an invisible single-layer eigen-density.
a_res = s.pi/k
phi = s.sin(k*r)/(k*r)
q_res = s.simplify(s.diff(phi,r).subs(r,a_res))
check('resonant_ball_trace', phi.subs(r,a_res))
check('resonant_ball_normal', q_res+k/s.pi)
check('resonant_ball_radial_PDE', s.diff(phi,r,2)+2*s.diff(phi,r)/r+k**2*phi)
check('resonant_ball_layer_inside_factor', a_res*s.exp(I*k*a_res)*q_res-1)
check('resonant_ball_all_angle_layer_moment', 4*s.pi*a_res**2*q_res*j0.subs(z,k*a_res))

# A complete annular source, with its old inner wall retained.
a=s.pi/(2*k)
b=3*s.pi/(2*k)
f=a*s.sin(k*(r-a))/r
check('annulus_PDE', s.diff(f,r,2)+2*s.diff(f,r)/r+k**2*f)
check('annulus_inner_zero', f.subs(r,a))
check('annulus_outer_zero', f.subs(r,b))
h_inner=s.simplify(s.diff(f,r).subs(r,a))
q_outer=s.simplify(s.diff(f,r).subs(r,b))
check('annulus_inner_normal', h_inner-k)
check('annulus_outer_normal', q_outer+k/3)
moment_inner=s.simplify(4*s.pi*a**2*h_inner*j0.subs(z,k*a))
moment_outer=s.simplify(-4*s.pi*b**2*q_outer*j0.subs(z,k*b))
check('annulus_complete_on_shell_source', moment_inner+moment_outer)
assert s.simplify(moment_inner) != 0
assert s.simplify(moment_outer) != 0

# Unit-plane physical l=1 normal coefficient on the SAME inner ball.
# All modes remain in the physical field; l=1 alone disproves a constant trace.
physical_l1 = s.simplify((3*I*k*(s.diff(j1,z)-j1*s.diff(h1,z)/h1)).subs(z,s.pi/2))
check('physical_ball_l1_exact', physical_l1-3*k/(1-I*s.pi/2))
assert s.simplify(physical_l1) != 0

payload={
    'arithmetic':'SymPy exact symbolic identities only',
    'checks':checks,
    'resonant_ball_density':str(q_res),
    'annulus_inner_source_moment':str(moment_inner),
    'annulus_outer_source_moment':str(moment_outer),
    'actual_unit_plane_ball_l1_normal_coefficient':str(physical_l1),
    'terminal_effect':'No original counterpair. Annular source cancels exactly but cannot match the actual unit-plane normal trace of its inner ball.',
}
target=out/'exact_tests_output.json'
target.write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
print(json.dumps(payload,indent=2))
