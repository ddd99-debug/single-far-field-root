from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json,hashlib,urllib.parse
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");D=A/'inputs/amendments/GOAL_DRIVEN_20261021'
spec=importlib.util.spec_from_file_location('archive_c157',A/'publication/archive_nonmodel_002.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OP=A/'publication/operations'/('amendment_complete_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'));m.OP.mkdir(parents=True)
commit='bacb482f252ff18eca4e468414f1781671df81d4';prefix='prompts/RETHLAS_C157_ACTUAL_TRACE_CERTIFICATE_20261021/amendments/GOAL_DRIVEN_20261021/'
for name in ['AUTHORIZATION_AND_SOURCES.json','REVIEW.md']:
 raw=m.api('contents/'+urllib.parse.quote(prefix+name,safe='/')+'?ref='+commit,raw=True);p=D/name
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
rows=[]
for line in (D/'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
 if not line.strip():continue
 digest,name=line.split(None,1);name=name.strip()
 assert Path(name).name==name
 raw=(D/name).read_bytes();actual=hashlib.sha256(raw).hexdigest();assert actual==digest,(name,actual,digest)
 rows.append({'file':name,'bytes':len(raw),'sha256':actual,'manifest_equal':True})
r={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','source_commit':commit,'all_manifest_entries':rows,'all_match':True}
(D/'CHECKSUM_VERIFICATION.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf8')
print(json.dumps(r))
