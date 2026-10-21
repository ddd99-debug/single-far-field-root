"""Complete finite-approximant real-point lower bound, NOT yet physical field."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np,json,hashlib,time
from certify_surface_002 import sincos,PI
from frequency_point_evaluator_001 import values
O=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rat(x):return [x.numerator,x.denominator]
data=json.loads((O/'FREQUENCY_FIELD_EXACT_INPUT_005.json').read_text())
src=np.array([[float.fromhex(x) for x in a] for a in data['sources_hex']])
coef=np.array([[complex(*(float.fromhex(v) for v in a)) for a in row] for row in data['coefficient_components_hex']])
audit=json.loads((O/'FREQUENCY_POINT_AUDIT_002.json').read_text())
analytic=json.loads((O/'FREQUENCY_ANALYTIC_001.json').read_text())
assert audit['script_sha256']==sha(O/'audit_frequency_point_002.py')
assert audit['evaluator_sha256']==sha(O/'frequency_point_evaluator_001.py')
assert audit['input_sha256']==analytic['input_sha256']==sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json')
assert analytic['script_sha256']==sha(O/'check_frequency_analytic_001.py')
eps=F(*audit['adopted_node_error']);de=F(*audit['adopted_dct_error']);E=F(*analytic['point_interpolation_error'])
theta=(2*np.arange(16)+1)*PI/32;nodes=sincos(theta)[1]
cosine=sincos(np.arange(16)[:,None]*theta[None,:])[1]
D=(np.where(np.arange(16)==0,1.,2.)/16)[:,None]*cosine
rho=153/200+nodes/200
records=[];t0=time.time()
log=O/'FREQUENCY_POINT_RUN_001.jsonl';assert not log.exists()
for p in range(32):
    c=F(304,25)+F(2*p+1,2)*F(141,400)/32
    kap=float(c)+(141/25600)*nodes
    rr=np.repeat(rho,16);kk=np.tile(kap,16)
    val=values(rr,kk,src,coef).reshape((16,16))
    assert np.max(abs(val))<2
    cc=D@val@D.T
    rawlower=float(cc[0,0]-np.sum(abs(cc))+abs(cc[0,0]))
    lower=F(rawlower)-961*eps-de-E
    row=dict(patch=p,kappa_interval=[rat(c-F(141,25600)),rat(c+F(141,25600))],
             computed_node_max_hex=float(np.max(abs(val))).hex(),
             computed_coefficients_hex=[[float(x).hex() for x in r] for r in cc],
             raw_lower_hex=rawlower.hex(),certified_lower=rat(lower))
    records.append(row)
    with log.open('a',encoding='utf8') as f:f.write(json.dumps(row)+'\n')
    print(json.dumps(dict(patch=p,finite_approximant_lower=float(lower),seconds=time.time()-t0)),flush=True)
assert len(records)==32 and [r['patch'] for r in records]==list(range(32))
lower=min(F(*r['certified_lower']) for r in records)
assert lower>F(4,5)
deps=['FREQUENCY_FIELD_EXACT_INPUT_005.json','FREQUENCY_POINT_RUN_001.jsonl','frequency_point_evaluator_001.py',
      'audit_frequency_point_002.py','FREQUENCY_POINT_AUDIT_002.json','FREQUENCY_ANALYTIC_001.json',
      'check_frequency_analytic_001.py','certify_surface_002.py','IEEE_ERROR_AUDIT_002.json','LEBESGUE_ELEMENTARY_003.json']
rec=dict(status='AUTHOR_FINITE_APPROXIMANT_FULL_RECTANGLE_POINT_CERTIFICATE',
         scope='Exact changed J5 approximant ONLY; no physical PDE error paid by this file.',
         rho_interval=[[19,25],[77,100]],kappa_interval=[[304,25],[1001,80]],
         observation='x0=r_*e2, evaluated at x0/rho',J=5,
         real_lower=rat(lower),advertised_real_lower=[4,5],nodes=8192,
         node_error=rat(eps),dct_error=rat(de),interpolation_error=rat(E),
         input_sha256=sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json'),
         artifact_sha256={n:sha(O/n) for n in deps},script_sha256=sha(Path(__file__)),
         seconds=time.time()-t0,independent_review='NONE')
(O/'FREQUENCY_POINT_CERTIFICATE_001.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(status=rec['status'],real_lower=float(lower),seconds=rec['seconds'])))
