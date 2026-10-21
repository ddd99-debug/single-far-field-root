from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json,hashlib,urllib.parse
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");D=A/'inputs/amendments/GOAL_DRIVEN_20261021';D.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('archive_c157',A/'publication/archive_nonmodel_002.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OP=A/'publication/operations'/('amendment_read_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'));m.OP.mkdir(parents=True)
commit='bacb482f252ff18eca4e468414f1781671df81d4';prefix='prompts/RETHLAS_C157_ACTUAL_TRACE_CERTIFICATE_20261021/amendments/GOAL_DRIVEN_20261021/'
records=[]
for name in ['HANDOFF.md','ADDENDUM.md','GOAL_SPEC.json','FUTURE_EXECUTION_POLICY.md','CHECKSUMS.sha256']:
 raw=m.api('contents/'+urllib.parse.quote(prefix+name,safe='/')+'?ref='+commit,raw=True)
 p=D/name
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
 records.append({'path':prefix+name,'commit':commit,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
record={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','source_commit':commit,'files':records,'remote_write':False}
(D/'READBACK.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
print((D/'HANDOFF.md').read_text())
