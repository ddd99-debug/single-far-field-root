from pathlib import Path
from fractions import Fraction as F
import json,hashlib
O=Path(__file__).resolve().parent;P=O.parents[1]
a=json.loads((P/'ESCAPE_ANGULAR_CERTIFICATE.json').read_text());b=json.loads((O/'independent_angular'/'ESCAPE_ANGULAR_CERTIFICATE.json').read_text())
assert {k:v for k,v in a.items() if k!='seconds_noncertificate'}=={k:v for k,v in b.items() if k!='seconds_noncertificate'}
rows=a['rows'];assert F(rows[0]['left'])==-1 and F(rows[-1]['right'])==1
assert all(F(x['right'])==F(y['left']) for x,y in zip(rows,rows[1:]))
def asum(q,n):return sum((F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n)),F(0))
pi_lo=F(a['pi_lower']);assert 0<pi_lo<16*asum(5,20)-4*asum(239,19)
mins=[]
for r in rows:
 left=F(r['left']);right=F(r['right']);assert -1<=left<right<=1
 pp=list(map(F,r['rho_plus']));mm=list(map(F,r['rho_minus']));assert 3<=pp[0]<pp[1]<=10 and 3<=mm[0]<mm[1]<=10
 width=pp[1]-mm[0];assert width==F(r['width_upper'])
 vertex=max(left,min(right,F(-1,2)));angular=(4*vertex**2+4*vertex-4)*F(25,2401);assert angular==F(r['angular_lower'])
 if width>0:
  lower=pi_lo*pi_lo/(width*width)+angular;assert lower==F(r['spectral_lower']) and lower>F(1001,1000);mins.append(lower)
assert len(rows)==13 and a['unresolved']==[] and a['complete']
geometry=json.loads((P/'ESCAPE_CORRECTION.json').read_text(),parse_float=str)['beta_after']
assert a['beta_plus']+a['beta_minus']==geometry
report={'scope':'Independent exact arithmetic and complete cover audit of root angular certificate after full proof reconstruction','mathematical_rerun_identical':True,'cells':len(rows),'cover_exact':True,'all_strict_inequalities':True,'minimum_lower':str(min(mins)),'minimum_lower_display':float(min(mins)),'margin_above_1001_over_1000':str(min(mins)-F(1001,1000)),'proof_sha256':hashlib.sha256((P/'ANGULAR_ENERGY_OBSTRUCTION.md').read_bytes()).hexdigest(),'code_sha256':hashlib.sha256((P/'escape_angular_certificate.py').read_bytes()).hexdigest(),'root_output_sha256':hashlib.sha256((P/'ESCAPE_ANGULAR_CERTIFICATE.json').read_bytes()).hexdigest()}
(O/'ANGULAR_PACKET_REVIEW.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
