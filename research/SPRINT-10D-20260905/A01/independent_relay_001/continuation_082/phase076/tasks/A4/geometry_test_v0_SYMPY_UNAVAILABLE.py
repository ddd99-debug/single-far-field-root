"""Exact symbolic checks for a geometry-only hostile pair; no scattering claim."""
import json
from pathlib import Path
import sympy as s

z, x, y, t = s.symbols('z x y t', real=True)
b = 4*s.sqrt(5)
r2 = x*x+y*y+z*z
Fm = (r2-4)**2-b*z-1
Fp = (r2-4)**2+b*z-1
axis = s.expand(Fm.subs({x:0,y:0}))
deriv = s.diff(axis,z)
resultant = s.simplify(s.resultant(axis,deriv,z))
assert resultant != 0
data = {
 'scope':'EXACT GEOMETRY ONLY; no same-data or physical field assertion',
 'F_minus':str(Fm), 'F_plus':str(Fp),
 'axis_boundary_critical_resultant':str(resultant),
 'origin_F_both':str(Fm.subs({x:0,y:0,z:0})),
 'sphere_r2_4_union_margin':'min(Fminus,Fplus) = -1 - 4 sqrt(5) |z| < 0',
 'outer_intersection_rho_squared':5,
 'inner_intersection_rho_squared':3,
 'outer_normal_dot':str(s.simplify(16*5-b*b)),
 'outer_normal_norm_squared':str(16*5+b*b),
 'outer_cosine':str(s.simplify((16*5-b*b)/(16*5+b*b))),
 'inner_cosine':str(s.simplify((16*3-b*b)/(16*3+b*b))),
 'south_axis_positive_split':{
  't_ge_1_over_b':'b*t - 1 >= 0; squared term is positive if equality',
  '0_le_t_le_1_over_b':'(t^2-4)^2 >= (4-1/80)^2 > 1',
  'small_interval_squared_lower':str((4-s.Rational(1,80))**2),
 },
 'radial_second_derivative':str(s.diff((t*t-4)**2-b*t*s.Symbol('mu')-1,t,2)),
 'hidden_pocket':'origin is outside both closures; sphere r=2 is inside their union',
 'exposed_outer_equator':'z=0,rho>sqrt(5) connects radially to infinity',
 'buried_inner_equator':'z=0,rho<sqrt(3) connects radially to origin',
}
assert data['outer_cosine']=='0'
assert data['inner_cosine']=='-1/4'
assert (4-s.Rational(1,80))**2 > 1
print(json.dumps(data,indent=2))
Path(__file__).with_name('geometry_output.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
