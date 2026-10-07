"""Exact pole widths and all-path coefficient-box checks, no sampled geometry."""
import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).resolve().parent
records=[]
for name in ['DEPARTURE_RESPONSE.json','REPAIR_RESPONSE.json']:
 d=json.loads((p/name).read_text(encoding='utf-8'));b=list(map(F,d['current_beta_strings']));z=list(map(F,d['eta_rational']));q=[x+y for x,y in zip(b,z)]
 width_plus=F(4)+q[8]-q[17]
 width_minus=F(4)+q[9]-q[0]
 H=max(map(abs,z))
 checks={'current_and_endpoint_in_box':all(F('-1/5')<=v<=F('9/5') for v in b+q),'positive_axis_width_gt_22_over_7':width_plus>F(22,7),'negative_axis_width_gt_22_over_7':width_minus>F(22,7),'material_speed_is_8_over_5':H==F(8,5)}
 records.append({'source':name,'current_beta':list(map(str,b)),'departure':list(map(str,z)),'endpoint_beta':list(map(str,q)),'positive_axis_width':str(width_plus),'negative_axis_width':str(width_minus),'additional_max_material_cost':str(H),'checks':checks})
 assert all(checks.values())
# Strictly preserved input: beta3 geometry and finite trial coefficients from frozen packet.
prior=json.loads((p.parent/'CURRENT_RESPONSE.json').read_text(encoding='utf-8'))['rows'][-1]
r=json.loads((p/'REPAIR_RESPONSE.json').read_text(encoding='utf-8'));d=json.loads((p/'DEPARTURE_RESPONSE.json').read_text(encoding='utf-8'))
identity={'beta3_exactly_frozen':all(F(a)==F(b) for a,b in zip(r['current_beta_strings'],prior['beta_rational'])),'beta3_base_trials_exactly_frozen':all(F(a)==F(b) for s,t in zip(r['base'],prior['shapes']) for u,v in zip(s['coeffs'],t['coeffs']) for a,b in zip(u,v)),'initial_and_repair_minus_endpoint_identical_geometry':d['rows'][-1]['beta_rational'][9:]==r['rows'][-1]['beta_rational'][9:],'initial_and_repair_minus_endpoint_identical_trials':d['rows'][-1]['shapes'][1]['coeffs']==r['rows'][-1]['shapes'][1]['coeffs']}
assert all(identity.values())
(p/'GEOMETRY_AUDIT.json').write_text(json.dumps({'scope':'Exact two-pole lower witnesses for BOTH directed widths; necessary tests only, no upper spectral conclusion','records':records,'identity_checks':identity},indent=2),encoding='utf-8')
print(json.dumps({'records':[{k:v for k,v in s.items() if k not in ['current_beta','departure','endpoint_beta']} for s in records],'identity_checks':identity},indent=2))
