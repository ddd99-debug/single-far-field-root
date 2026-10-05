from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
a=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_113")
rows=[]
for name in ('adapt_publication.py','c113_contract.py','publish_stage.py','inspect_and_bind_current_whitespace.py','curate_stage.py'):
 p=a/'runtime/publication'/name; b=p.read_bytes(); rows.append({'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
v={'observed_utc':datetime.now(timezone.utc).isoformat(),'purpose':'Current helper byte binding after exact-schema and narrower raw-corpus curation','changes_from_initial_stage_literal_adaptation':['curate_stage.py excludes three explicitly LOCAL_ONLY raw corpus filenames','READ_EVENTS schema admits current line/read_start/read_end metadata; command must be literal read_source.ps1'],'private_guard_unchanged':True,'new_remote_writes':False,'new_model_requests':False,'files':rows}
p=a/'runtime/publication/HELPER_FINAL_BINDING.json'; assert not p.exists(); p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'bound_helpers':len(rows),'remote_writes':False}))
