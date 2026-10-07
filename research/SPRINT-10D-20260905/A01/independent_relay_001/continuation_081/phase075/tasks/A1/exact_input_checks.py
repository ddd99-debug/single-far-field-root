import json
from fractions import Fraction
from pathlib import Path
p=Path(__file__).resolve().parent
d=json.loads((p/'CURRENT_RESPONSE.json').read_text());old=p.parents[2]/'phase_074'
f=json.loads((old/'UPDATED_FINITE_RESPONSE.json.review_fixture.json').read_text(encoding='utf-8-sig'))['rows'][1]
checks={}
for i,s in enumerate(['plus','minus']):
 checks[s+'_base_trial_exact_same']=all(Fraction(str(a))==Fraction(str(b)) for z,y in zip(d['base'][i]['coeffs'],f[s]['coeffs']) for a,b in zip(z,y))
checks['exact_beta2']=all(Fraction(b)==Fraction(str(v)) for b,v in zip(d['beta2_strings'],f['plus_control']+f['minus_control']))
checks['whole_segment_coefficient_box']=all(Fraction('-.2')<=Fraction(b)+Fraction(e)<=Fraction('1.8') and Fraction('-.2')<=Fraction(b)<=Fraction('1.8') for b,e in zip(d['beta2_strings'],d['eta_rational']))
(p/'EXACT_INPUT_CHECKS.json').write_text(json.dumps(checks,indent=2));print(checks)
assert all(checks.values())
