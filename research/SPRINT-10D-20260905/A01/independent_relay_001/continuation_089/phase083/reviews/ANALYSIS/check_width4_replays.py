from pathlib import Path
import json,hashlib,shutil
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
A=O.parents[1]/'tasks'/'A1';D=O/'independent_width4';rows=[]
names=['MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json','MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json','MINIMAL_WIDTH4_ENDPOINT_NORMS.json','MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json','MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json','MINIMAL_WIDTH4_ANGULAR_BOUNDS.json']
for n in names:
 a=A/n;b=D/n;x=json.loads(a.read_text(encoding='utf-8'));y=json.loads(b.read_text(encoding='utf-8'))
 omit=['elapsed_seconds','input_sha256','input_hashes']
 assert {k:v for k,v in x.items() if k not in omit}=={k:v for k,v in y.items() if k not in omit},n
 rows.append({'name':n,'all_mathematical_fields_identical':True,'author_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'independent_sha256':hashlib.sha256(b.read_bytes()).hexdigest(),'differing_fields':[k for k in set(x)|set(y) if x.get(k)!=y.get(k)]})
 shutil.copy2(a,D/('author_'+n))
a=json.loads((D/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json').read_text())
from fractions import Fraction as F
def iv(d):return F(int(d['lo_num']),2**d['denominator_power_two']),F(int(d['hi_num']),2**d['denominator_power_two'])
for r,lo,hi,tail in zip(a['records'],['553.5448','261.3989'],['557.6945','263.4737'],['.000123712','.000061856']):
 x=iv(r['actual_H2_norm']);assert F(lo)<x[0]<=x[1]<F(hi)
 assert iv(next(t['actual_tail_upper'] for t in r['tails'] if t['global_angular_cutoff']==128))[1]<F(tail)
opt=json.loads((D/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json').read_text());v=iv(opt['actual_L_M_C_enclosure']);assert F('-.837873')<v[0]<=v[1]<F('-.822107')
out={'scope':'Complete independent execution of selected width4 two-wall source certificate plus endpoint/directional integration, physical binding, point/optical/H2/tail programs','all_mathematical_fields_identical':True,'comparisons':rows,'H2_global_degree128_tail_and_optical_strict_outer_boxes_exact':True,'source_replay_seconds':json.loads((D/names[0]).read_text())['elapsed_seconds']}
(O/'WIDTH4_REPLAYS_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
