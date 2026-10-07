"""Exact byte-bound endpoint/path audit; not a physical field certificate."""
from fractions import Fraction as F
from decimal import Decimal
from pathlib import Path
import hashlib,json

out=Path(__file__).resolve().parent
author=out.parent.parent/'tasks'/'A2'
def read(name):
 raw=(author/name).read_bytes()
 return json.loads(raw,parse_float=Decimal),hashlib.sha256(raw).hexdigest()
def fr(v): return F(str(v))
cert,cert_hash=read('CERT_INPUTS.json')
rows=[];pins={'CERT_INPUTS.json':cert_hash};cum=F(0)
for case,rec in enumerate(cert):
 beta=list(map(fr,rec['beta']))
 rows.append({'case':case,'all_beta_in_box':all(F(-1,5)<=b<=F(9,5) for b in beta),
  'plus_control_matches_beta':list(map(fr,rec['plus_control']))==beta[:9],
  'minus_control_matches_beta':list(map(fr,rec['minus_control']))==beta[9:],
  'complete_solve_record_plus_control_matches':list(map(fr,rec['plus']['control']))==beta[:9],
  'complete_solve_record_minus_control_matches':list(map(fr,rec['minus']['control']))==beta[9:]})
steps=[]
for i in range(len(cert)-1):
 current,h=read(f'CURRENT_{i:02d}.json');pins[f'CURRENT_{i:02d}.json']=h
 update,h=read(f'UPDATE_{i:02d}.json');pins[f'UPDATE_{i:02d}.json']=h
 before=list(map(fr,cert[i]['beta']));after=list(map(fr,cert[i+1]['beta']))
 exact=[a-b for a,b in zip(after,before)]
 recorded=[fr(update['fraction'])*fr(e) for e in update['eta']]
 maxstep=max(map(abs,exact));cum+=maxstep
 steps.append({'step':i,'current_beta_matches_cert':list(map(fr,current['beta']))==before,
  'new_beta_matches_cert':list(map(fr,update['new_response']['beta']))==after,
  'new_trial_coeffs_match_cert':all(update['new_response'][side]['coeffs']==cert[i+1][side]['coeffs'] for side in ['plus','minus']),
  'exact_eta':[str(e) for e in exact],
  'max_exact_parameter_speed':str(maxstep),
  'recorded_eta_max_decimal_mismatch':str(max(abs(a-b) for a,b in zip(exact,recorded))),
  'active_faces_respected':all((b!=F(-1,5) or e>=0) and (b!=F(9,5) or e<=0) for b,e in zip(before,exact))})
result={'scope':'Independent exact parameter/fixture consistency only. No PDE or numeric norm acceptance.',
 'input_hashes':pins,'endpoints':rows,'steps':steps,
 'cumulative_max_parameter_speed':str(cum),
 'linear_segments_legal_in_beta_box':all(r['all_beta_in_box'] for r in rows),
 'proof_scope':'Convex beta box retains previously reconstructed geometry margins on all coefficient segments.'}
(out/'endpoint_consistency_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
print(json.dumps(result,indent=2))
