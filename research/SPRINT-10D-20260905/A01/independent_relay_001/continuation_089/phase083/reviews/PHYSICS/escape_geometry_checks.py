"""Independent exact endpoint and common-origin axial-width audit.
Root's discovery output is read as exact written decimal data, not a PDE certificate.
"""
from fractions import Fraction as F
from decimal import Decimal
from pathlib import Path
import json,hashlib
out=Path(__file__).resolve().parent
phase=out.parent.parent
def load(p):return json.loads(p.read_text(encoding='utf8'),parse_float=Decimal)
def fs(v):return F(str(v))
frozen_path=phase/'tasks/A2/FROZEN_ENDPOINTS.json'
escape_path=phase/'ESCAPE_CORRECTION.json'
exact_path=phase/'tasks/A2/EXACT_ESCAPE_STEP.json'
frozen=load(frozen_path);escape=load(escape_path);exact_escape=load(exact_path)
seq=[list(map(fs,r['beta'])) for r in frozen]
new=list(map(fs,escape['beta_after']))
base=list(map(fs,escape['beta_before']))
steps=[max(abs(a-b) for a,b in zip(t,s)) for s,t in zip(seq,seq[1:])]
eta=[a-b for a,b in zip(new,base)]
positive=4+new[8]-new[17]
negative=4+new[9]-new[0]
result={'scope':'Exact geometry and axial lower bounds for common-origin directed radial widths only; no physical residual certification and no sufficient matching condition',
 'input_hashes':{str(p.relative_to(phase)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [frozen_path,escape_path,exact_path]},
 'five_endpoint_beta_boxes':[all(F(-1,5)<=b<=F(9,5) for b in row) for row in seq],
 'first_four_cumulative_speed':str(sum(steps,F(0))),
 'matches_five_endpoint_theorem_cost':sum(steps,F(0))==F(1818574009400569,10**15),
 'escape_base_matches_case4':base==seq[-1],
 'escape_beta_in_same_box':all(F(-1,5)<=b<=F(9,5) for b in new),
 'escape_response_beta_matches':list(map(fs,escape['new_response']['beta']))==new,
 'escape_response_controls_match':list(map(fs,escape['new_response']['plus']['control']))==new[:9] and list(map(fs,escape['new_response']['minus']['control']))==new[9:],
 'escape_exact_eta':[str(e) for e in eta],
 'escape_max_parameter_speed':str(max(map(abs,eta))),
 'all_five_steps_cumulative_speed':str(sum(steps,F(0))+max(map(abs,eta))),
 'positive_axis_rho_plus':str(8+new[8]),'positive_axis_rho_minus':str(4+new[17]),
 'negative_axis_rho_minus':str(8+new[9]),'negative_axis_rho_plus':str(4+new[0]),
 'positive_directed_width_lower':str(positive),'negative_directed_width_lower':str(negative),
 'positive_lower_gt_pi_using_22_over7':positive>F(22,7),
 'negative_lower_gt_pi_using_22_over7':negative>F(22,7),
 'geometry_reason':'Same convex beta box retains independently checked positive origin radial normal, reach>3/20, protected distinctness>=17/10, support/core and radial exterior access on complete segment.',
 'limitation':'These are lower bounds from actual axis rays, not claims locating global width maxima. Passing both tests at this common origin does not prove a spectral resonance, equal data, or absence of every other uniqueness exclusion.'}
(out/'escape_geometry_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
print(json.dumps(result,indent=2))
