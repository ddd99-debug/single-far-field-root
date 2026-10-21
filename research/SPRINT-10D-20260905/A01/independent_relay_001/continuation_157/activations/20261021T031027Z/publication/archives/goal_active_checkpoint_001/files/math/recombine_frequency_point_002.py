"""Recombine SAME complete point nodes with corrected absolute-operation audit.

Preserves certificate001/audits001,002. No new numerical evaluation is claimed.
"""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):return json.loads((O/n).read_text())
def rat(x):return [x.numerator,x.denominator]
old=read('FREQUENCY_POINT_CERTIFICATE_001.json')
for n,digest in old['artifact_sha256'].items():assert sha(O/n)==digest
assert old['script_sha256']==sha(O/'certify_frequency_point_001.py')
audit=read('FREQUENCY_POINT_AUDIT_003.json')
assert audit['script_sha256']==sha(O/'audit_frequency_point_003.py')
assert audit['evaluator_sha256']==sha(O/'frequency_point_evaluator_001.py')
assert audit['input_sha256']==old['input_sha256']==sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json')
eps=F(*audit['adopted_node_error']);de=F(*audit['adopted_dct_error'])
assert F(int(audit['node_error_hex'][0],16),int(audit['node_error_hex'][1],16))<eps
assert F(int(audit['dct_total_error_hex'][0],16),int(audit['dct_total_error_hex'][1],16))<de
E=F(*read('FREQUENCY_ANALYTIC_001.json')['point_interpolation_error'])
rows=[json.loads(s) for s in (O/'FREQUENCY_POINT_RUN_001.jsonl').read_text().splitlines()]
assert len(rows)==32 and [r['patch'] for r in rows]==list(range(32))
lowers=[]
for p,r in enumerate(rows):
    left=F(304,25)+p*F(141,12800);right=left+F(141,12800)
    assert [F(*x) for x in r['kappa_interval']]==[left,right]
    assert F(float.fromhex(r['computed_node_max_hex']))<2
    assert len(r['computed_coefficients_hex'])==16 and all(len(a)==16 for a in r['computed_coefficients_hex'])
    lower=F(float.fromhex(r['raw_lower_hex']))-961*eps-de-E
    lowers.append(lower)
lower=min(lowers);assert lower>F(4,5)
rec=dict(old)
rec.update(status='AUTHOR_FINITE_APPROXIMANT_FULL_RECTANGLE_POINT_CERTIFICATE_CORRECTED_AUDIT',
           real_lower=rat(lower),node_error=rat(eps),dct_error=rat(de),
           correction='Audit003 counts4N+10 absolute operations for weighted sum; SAME nodes and DCT data; no reevaluation',
           supersedes='FREQUENCY_POINT_CERTIFICATE_001.json; old evidence preserved',
           original_certificate_sha256=sha(O/'FREQUENCY_POINT_CERTIFICATE_001.json'),
           corrected_audit_sha256=sha(O/'FREQUENCY_POINT_AUDIT_003.json'),
           corrected_audit_script_sha256=sha(O/'audit_frequency_point_003.py'),
           recombiner_sha256=sha(Path(__file__)))
(O/'FREQUENCY_POINT_CERTIFICATE_002.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(status=rec['status'],real_lower=float(lower),advertised=[4,5])))
