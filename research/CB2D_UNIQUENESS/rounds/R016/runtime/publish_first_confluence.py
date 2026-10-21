from pathlib import Path
import json,hashlib,datetime
from publication import publish,readback
R=Path(__file__).resolve().parents[1];REPO=R.parents[3]
tag='FIRST_CONFLUENCE_001'
assert not (R/'delivery'/f'{tag}_PUBLICATION.json').exists()
names=[]
for p in (R/'results/frozen').rglob('*'):
 if p.is_file():names.append(p)
for p in (R/'results').iterdir():
 if p.is_file():names.append(p)
for p in (R/'input/prompts').glob('*_002.md'):names.append(p)
for stage in ['MAIN_001','P_001','C_001','R_001','MAIN_002','P_002','C_002','R_002']:
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','COMPLETION.json','FINAL.md']:
  p=R/'runtime/dispatches'/stage/name
  if p.is_file():names.append(p)
for pattern in ['DELIVERY_*.json','MAIN_INPUT_DELIVERY_*.json']:
 names.extend((R/'runtime').glob(pattern))
for name in ['INPUT_FIXED_001_REMOTE_READBACK.json','INPUT_FIXED_001_PUBLICATION.json','INPUT_FIXED_001_ISOLATION.json']:
 names.append(R/'delivery'/name)
names.extend(R/'runtime'/n for n in ['HISTORY_ADDENDUM_002.json','run_native.py','production_watchdog.py','control_rpc.py','freeze_stage.py','observe_native.py','deliver_scoped.py','deliver_stage_to_main.py','publication.py','publish_first_confluence.py'])
reading=[]
for stage,name in [('MAIN_001','PERSONAL_DERIVATION_001.md'),('P_001','PERSONAL_DERIVATION_001.md'),('C_001','PERSONAL_CONSTRUCTION_001.md'),('R_001','TARGETED_CHALLENGE_001.md')]:
 p=R/'results/frozen'/stage/name;b=p.read_bytes()
 reading.append({'path':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'read_scope':'Full mathematical body, split tool reads to avoid truncation; coordinator own reading, not independent terminal acceptance'})
p=R/'results/COORDINATOR_READING_ADDENDUM_002.json'
assert not p.exists()
p.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'record_is_current_not_historical':True,'files':reading,'duplicate_disk_proof':'R002 exact fixed baseline, full text read after P001 first draft; native P informed only in P002'},indent=2)+'\n',encoding='utf-8');names.append(p)
ref,paths=publish(tag,[p.relative_to(REPO).as_posix() for p in names])
result=readback(tag,ref,paths)
print(json.dumps({'commit':ref,'files':len(paths),'all_equal':result['all_equal']}))
