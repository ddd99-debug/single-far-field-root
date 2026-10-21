"""Adapt inspected C157 point graph/audit for new actual inputs and ranges."""
from pathlib import Path
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
OLD=ROOT/'data/c158.refs/dependencies/C157/fetched/math';O=ROOT/'results/c158/certificate_006'
provenance=[]
for old,new in [('frequency_point_evaluator_001.py','point_evaluator_006.py'),('audit_frequency_point_003.py','point_audit_006.py')]:
    raw=(OLD/old).read_bytes();s=raw.decode('utf8')
    s=s.replace('K0=19737/1600;H=177/1000','K0=33/2;H=1/4')
    s=s.replace('>.4 and np.max(rr)<1.704','>.353 and np.max(rr)<1.717')
    s=s.replace('coef[5]','coef[9]').replace('range(4,-1,-1)','range(8,-1,-1)')
    s=s.replace('N=2564','N=4496').replace('FREQUENCY_FIELD_EXACT_INPUT_005.json','INPUT.json')
    s=s.replace('rho=B(F(19,25),F(77,100),F(1,2**44))','rho=B(F(3,4),F(5,6),F(1,2**42))')
    s=s.replace('kap=B(F(304,25),F(1001,80),F(1,2**44))','kap=B(F(65,4),F(67,4),F(1,2**42))')
    s=s.replace('F(2,5)**2,F(1704,1000)**2','F(353,1000)**2,F(1717,1000)**2')
    s=s.replace('B(F(19737,1600),e=13*u)','B(F(33,2))').replace('B(F(177,1000),e=u)','B(F(1,4))')
    s=s.replace('M=S[5]','M=S[9]')
    s=s.replace('assert E<F(1,10**7)','assert E<F(1,10**6)')
    s=s.replace('EXACT_J5_POINT_IEEE_AUDIT','EXACT_C158_J9_POINT_IEEE_AUDIT')
    s=s.replace('adopted_node_error=[1,10**7]','adopted_node_error=[1,10**6]')
    s=s.replace('frequency_point_evaluator_001.py','point_evaluator_006.py').replace('FREQUENCY_POINT_AUDIT_003.json','POINT_IEEE_AUDIT.json')
    p=O/new;assert not p.exists();p.write_text(s)
    provenance.append(dict(source=str(old),source_sha256=hashlib.sha256(raw).hexdigest(),adapted=new,adapted_sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
(O/'POINT_SOURCE_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
