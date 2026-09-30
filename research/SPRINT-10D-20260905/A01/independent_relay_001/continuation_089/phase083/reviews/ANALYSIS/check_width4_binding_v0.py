from pathlib import Path
from fractions import Fraction as F
import json, hashlib, shutil
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'): O=Path('\\\\?\\'+str(O))
A1=O.parents[1]/'tasks'/'A1'; A2=O.parents[1]/'tasks'/'A2'
D=O/'independent_width4';D.mkdir(exist_ok=True)
def read(p):return json.loads(p.read_text(),parse_float=F)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
f=read(A1/'MINIMAL_WIDTH4_INPUT.json');cur=read(A2/'REFINED_ESCAPE_BEFORE.json');new=read(A2/'REFINED_LARGER_RESPONSE.json')['new_response'];ret=read(A2/'RETAINED_FROZEN_ENDPOINTS.json')
counts={}
for s,d in f['sides'].items():
 assert list(map(F,d['current_control']))==cur[s]['control']==ret[0][s+'_control']
 assert list(map(F,d['new_control']))==new[s]['control']==ret[1][s+'_control']
 eta=[F(y)-F(x) for x,y in zip(d['current_control'],d['new_control'])]
 assert list(map(F,d['eta']))==eta
 for key,raw,idx in [('current_coeffs',cur,0),('new_coeffs',new,1)]:
  assert [[F(x) for x in z] for z in d[key]]==raw[s]['coeffs']==ret[idx][s+'_coeffs']
 cols=cur[s]['derivative_coeffs']
 assert len(cols)==9 and all(len(c)==97 for c in cols)
 exact=[[sum((eta[j]*cols[j][n][a] for j in range(9)),F(0)) for a in range(2)] for n in range(97)]
 assert [[F(x) for x in z] for z in d['selected_derivative_coeffs']]==exact,s
 counts[s]={'exact_selected_complex_coefficients':97,'source_columns':9,'eta_linf':str(max(map(abs,eta)))}
for n in ['MINIMAL_WIDTH4_INPUT.json','minimal_width4_interval_jets.py','minimal_width4_derivative_certificate.py','minimal_width4_angular_arithmetic.py','minimal_width4_directional_norm_certificate.py']:
 shutil.copy2(A1/n,D/n)
out={'scope':'Independent exact rational width4 collapsed W and retained primal binding','hashes':{str(p.name):sha(p) for p in [A1/'MINIMAL_WIDTH4_INPUT.json',A2/'REFINED_ESCAPE_BEFORE.json',A2/'REFINED_LARGER_RESPONSE.json',A2/'RETAINED_FROZEN_ENDPOINTS.json']},'sides':counts,'every_selected_W_coefficient_exact':True,'all_primal_coefficients_and_controls_equal_retained_cases_0_1':True}
(O/'WIDTH4_INPUT_BINDING_REVIEW.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
