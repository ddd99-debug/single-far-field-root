from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
status=json.loads((R/'main/COMPLETION.json').read_text(encoding='utf-8'))
assert status['exit_code']==0 and status['final_exists']
src=ROOT/'native/generation/results/cb2d/CB2D-R001-20261016/recovery/R006_REVIEW_RECOVERY_01'
names=['POSTHOC_INTEGRATION.md','READ_LEDGER.json','CLAIM_TABLE.md','NEXT_DECISION.md']
if (src/'DEPENDENCY_GRAPH.mmd').exists():names.append('DEPENDENCY_GRAPH.mmd')
assert all((src/name).is_file() for name in names)
freeze=ROOT/'reviews/frozen_author';freeze.mkdir(parents=True,exist_ok=True)
assert not (freeze/'AUTHOR_PACKET_MANIFEST.json').exists(),'Do not replace an already frozen author packet'
entries=[]
for name in names:
 data=(src/name).read_bytes();(freeze/name).write_bytes(data);(ROOT/'native/checker/frozen'/name).write_bytes(data)
 entries.append({'file':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'author_original':str(src/name),'status':'AUTHOR_POSTHOC_AUDIT_NOT_YET_REVIEWED'})
manifest={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fixed_sealed_baseline':'f2dca3b52dd6849c7c80390443edceaec896e717','author_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','author_turn_id':'01a14f34-cb21-7e13-ade6-252abdecab79','files':entries,'historical_R006_review':False}
data=(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode();(freeze/'AUTHOR_PACKET_MANIFEST.json').write_bytes(data);(ROOT/'native/checker/frozen/AUTHOR_PACKET_MANIFEST.json').write_bytes(data)
(R/'AUTHOR_FREEZE_RECEIPT.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'frozen_files':len(entries),'at_utc':manifest['frozen_at_utc'],'main_completed':True}))
