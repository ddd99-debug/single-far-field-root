"""Exact symbolic checks for a geometry-only hostile pair; no scattering claim."""
import json
from pathlib import Path
from fractions import Fraction as Q

# Boundary criticality on the axis would imply BOTH polynomials vanish at s=z^2:
# q(s)=3s^2-8s-15; r(s)=s^3-8s^2+16s-5.
# The exact polynomial identity 9r=(3s-16)q+(61s-285) forces s=285/61.
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
q=list(map(Q,[-15,-8,3]))
r=list(map(Q,[-5,16,-8,1]))
prod=mul(list(map(Q,[-16,3])),q)
remainder=[9*r[i]-prod[i] for i in range(4)]
assert remainder == list(map(Q,[-285,61,0,0]))
sc=Q(285,61)
qc=3*sc*sc-8*sc-15
assert qc == Q(48780,3721) > 0
b_squared=Q(80)
data = {
 'scope':'EXACT GEOMETRY ONLY; no same-data or physical field assertion',
 'F_minus':'(x^2+y^2+z^2-4)^2 - 4 sqrt(5) z - 1',
 'F_plus':'(x^2+y^2+z^2-4)^2 + 4 sqrt(5) z - 1',
 'axis_critical_elimination':{
  'q':'3s^2-8s-15', 'r':'s^3-8s^2+16s-5',
  'identity':'9r=(3s-16)q+(61s-285)',
  'checked_remainder_coefficients':[str(v) for v in remainder],
  'forced_s':str(sc), 'q_at_forced_s':str(qc),
  'conclusion':'q and r have no common root; no boundary critical point',
 },
 'origin_F_both':'15',
 'sphere_r2_4_union_margin':'min(Fminus,Fplus) = -1 - 4 sqrt(5) |z| < 0',
 'outer_intersection_rho_squared':5,
 'inner_intersection_rho_squared':3,
 'outer_normal_dot':str(16*5-b_squared),
 'outer_normal_norm_squared':str(16*5+b_squared),
 'outer_cosine':str((16*5-b_squared)/(16*5+b_squared)),
 'inner_cosine':str((16*3-b_squared)/(16*3+b_squared)),
 'south_axis_positive_split':{
  't_ge_1_over_b':'b*t - 1 >= 0; squared term is positive if equality',
  '0_le_t_le_1_over_b':'(t^2-4)^2 >= (4-1/80)^2 > 1',
  'small_interval_squared_lower':str((4-Q(1,80))**2),
 },
 'radial_second_derivative':'12t^2-16',
 'hidden_pocket':'origin is outside both closures; sphere r=2 is inside their union',
 'exposed_outer_equator':'z=0,rho>sqrt(5) connects radially to infinity',
 'buried_inner_equator':'z=0,rho<sqrt(3) connects radially to origin',
}
assert data['outer_cosine']=='0'
assert data['inner_cosine']=='-1/4'
assert (4-Q(1,80))**2 > 1
print(json.dumps(data,indent=2))
Path(__file__).with_name('geometry_output.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
