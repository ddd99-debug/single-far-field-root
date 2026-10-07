from fractions import Fraction as F
import json
from pathlib import Path

# Exact arithmetic for the analytic spheroid coercivity certificate.
c=F(6,5)
curvature_min=1/c**2
poincare_lower=2/c**3
potential_upper=c**3*(c+1)*(c*c-1)**2
gap=curvature_min*poincare_lower-potential_upper
assert gap>0
equiv_lhs=c**8*(c+1)*(c*c-1)**2
assert equiv_lhs<2
out={
  'aspect_ratio':str(c),
  'curvature_lower_scale_a1':str(curvature_min),
  'poincare_lower_scale_a1':str(poincare_lower),
  'potential_upper_scale_a1':str(potential_upper),
  'strict_form_gap_scale_a1':str(gap),
  'equivalent_left_side':str(equiv_lhs),
  'equivalent_right_side':'2',
  'certificate':'Exact rational inequality only; geometric bounds proved in PROOF.md.',
}
print(json.dumps(out,indent=2))
Path(__file__).with_name('exact_certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
