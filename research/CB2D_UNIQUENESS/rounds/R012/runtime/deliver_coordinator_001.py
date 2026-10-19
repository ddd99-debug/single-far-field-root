"""Snapshot current outer-coordinator mathematics into the original main's inbox."""
from pathlib import Path
import json,hashlib,datetime,os
R=Path(__file__).resolve().parents[1]
stage='COORDINATOR_001'
dst=R/'native/generation/input/inbox'/stage
assert not dst.exists(), 'Do not overwrite a delivered snapshot'
dst.mkdir(parents=True)
rows=[]
for name in ['ENTRY_SCOPE_AND_CALIBRATION_001.md','COORDINATOR_LOCAL_TWO_PHASE_DIAGNOSTIC_001.md','COORDINATOR_ADJOINT_PAIRING_001.md']:
    src=R/'results'/name
    b=src.read_bytes();(dst/name).write_bytes(b)
    rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'source':str(src)})
entry={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'SNAPSHOT_READY','folder':'input/inbox/'+stage,'authorship':'outer coordinator; not a replacement main or independent reviewer','scope':'Mathematical diagnostics and calibration only; not a new exclusion','files':rows}
(dst/'SNAPSHOT_MANIFEST.json').write_text(json.dumps(entry,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
statusfile=R/'native/generation/input/R012_INBOX_STATUS.json'
status=json.loads(statusfile.read_text(encoding='utf-8'));assert stage not in status['entries']
status['entries'][stage]=entry
tmp=statusfile.with_suffix('.tmp');tmp.write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');os.replace(tmp,statusfile)
(R/'runtime/MAIN_INPUT_DELIVERY_COORDINATOR_001.json').write_text(json.dumps(entry,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'stage':stage,'files':len(rows),'status':'SNAPSHOT_READY'}))
