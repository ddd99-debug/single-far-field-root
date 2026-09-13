"""Independent extra checks using the manually transcribed certificate module.

Importing cert deliberately replays its complete mathematical certificate first.
No markdown/proof extraction is performed.
"""
from pathlib import Path
import json
import cert as c

phi={l:c.jb[l]*c.ya[l]-c.yb[l]*c.ja[l] for l in [1,2,4,5,6]}
assert all(not z.lo<=0<=z.hi for z in phi.values())
exact1=(c.b-c.a)/(c.a**2*c.b**2)
exact2=3*(c.b-c.a)*(3+c.a*c.b)/(c.a**3*c.b**3)
diff1=phi[1]-exact1
diff2=phi[2]-exact2
assert diff1.lo<=0<=diff1.hi
assert diff2.lo<=0<=diff2.hi
assert c.UP.multiply(c.b.hi,c.b.hi)<c.D(49)
assert c.small.hi<c.D('4.169e-35')
assert len(c.cells)==1
assert c.D(c.cells[0]['q'])<c.D('.288140')
assert c.D(c.cells[0]['Pnorm'])<c.D('5.623')
for ans,lo,hi in zip(c.answers,['111320','53365','-41184'],['111322','53367','-41181']):
    assert c.D(lo)<c.D(ans['determinant'][0])
    assert c.D(ans['determinant'][1])<c.D(hi)
    assert max(map(c.D,ans['global_solution_errors']))<c.D('3e-63')
out={
  'scope':'Certificate replay checks, extra radial exclusions, and numerical consistency of analytically checked closed forms',
  'phi_l_b':{str(l):z.out() for l,z in phi.items()},
  'phi1_closed_form':exact1.out(),
  'phi2_closed_form':exact2.out(),
  'phi1_difference_interval':diff1.out(),
  'phi2_difference_interval':diff2.out(),
  'b_squared_upper':str(c.UP.multiply(c.b.hi,c.b.hi)),
  'coarse_certificate_bounds':'all asserted',
  'closed_form_identity_note':'The difference intervals are consistency checks. The identities are proved by independently expanding the elementary j1/y1 and j2/y2 formulas with sin(b)=sin(a), cos(b)=cos(a).'
}
target=Path(__file__).resolve().parent
target.joinpath('EXTRA_RADIAL.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out),flush=True)
