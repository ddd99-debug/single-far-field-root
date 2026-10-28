from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1];P=A/'publication';T=A/'terminal'
assert not T.exists() or (T.is_dir() and not any(T.iterdir())),'No terminal overwrite'
T.mkdir(exist_ok=True)
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
M=P/'snapshots/mathematics_001';pub=load(M/'PUBLISHED.json');rb=load(M/'REMOTE_READBACK.json')
assert rb['all_new_paths_raw_equal'] and rb['commit']==pub['commit']
proc=load(A/'runtime/OWNED_TERMINATION_READBACK.json')
assert proc['author_inflight']==proc['public_review_inflight']==proc['native_registered_verification_inflight']==0
goal=load(A/'runtime/PROTECTED_GOAL_CLOSEOUT_READONLY.json');assert goal['status']=='paused'
status=load(A/'coordinator/STATUS.json');contract=load(A/'RUN_CONTRACT.json')
for src,name in [(M/'PUBLISHED.json','MATHEMATICS_PUBLICATION.json'),(M/'REMOTE_READBACK.json','MATHEMATICS_RAW_READBACK.json'),(A/'runtime/OWNED_TERMINATION_READBACK.json','OWNED_TERMINATION_READBACK.json'),(A/'runtime/PROTECTED_GOAL_CLOSEOUT_READONLY.json','PROTECTED_GOAL_READONLY.json')]:
    shutil.copyfile(src,T/name)
if (A/'runtime/QUOTA_CLOSEOUT_OBSERVATION.json').exists():shutil.copyfile(A/'runtime/QUOTA_CLOSEOUT_OBSERVATION.json',T/'QUOTA_OBSERVATION.json')
receipt={'at':now(),'activation_id':contract['activation_id'],'T0':contract['T0'],'T0_Beijing':contract['T0_Beijing'],'fixed_deadline':None,'terminal_verdict':'CHECKPOINT','outcome':'W9_NO_NEW_CARRYING_ESTIMATE','second_half_established':False,'new_native_accepted_facts':0,'public_review_verdict':status['public_independent_verdict'],'native_registration':'BLOCKED_INHERITED_NOT_RETRIED','mathematics_commit':pub['commit'],'mathematics_new_paths':len(rb['files']),'mathematics_all_paths_raw_equal':True,'mathematics_readback_sha256':sha((M/'REMOTE_READBACK.json').read_bytes()),'owned_author_inflight':0,'owned_public_review_inflight':0,'owned_native_registered_verification_inflight':0,'owned_watch_created':False,'old_goal_readback':'paused','old_goal_changed':False,'stop_event':'First complete independent public review returned; finite W9 scope closed','automatic_next_stage':False,'Pharos_started':False,'Horizon_started':False,'Lean_claim':False,'main_changed':False,'PR91_changed':False,'local_branch_or_index_changed':False,'C064_pushed':False,'canonical_control_changed':False,'quota_reset_action':False,'new_paid_backend':False,'terminal_readback':'Performed after this immutable receipt is published; exact results returned in chat and saved locally, not recursively self-embedded.'}
receipt['input_fixed_commit']=pub['commit']
receipt['input_task_sha256']=contract['task_sha256']
receipt['input_task_bytes']=contract['task_bytes']
save(T/'FINAL_RECEIPT.json',receipt)
prefix=A.relative_to(Path('G:/RH_A01_20260908_001/publication')).as_posix()+'/publication/archives/mathematics_001/'
base='https://github.com/ddd99-debug/single-far-field-root/blob/'+pub['commit']+'/'+prefix
text='''# W9 terminal receipt

CHECKPOINT / D — NO_NEW_CARRYING_ESTIMATE. The second half, new physical
endpoint and general CB problem remain unproved. Finite upper prices and
an ordinary-far-field L2 contraction do not certify a full-Y budget. Public independent
review verdict: **'''+status['public_independent_verdict']+'''** at the exact scope
of its saved report; native registration remains BLOCKED, with zero new
registered facts. No Lean result is claimed.

Both author turns and the sole independent public review completed and
their native processes exited. The owned PID check confirms no author or
review in flight. No watch, new Goal, Pharos job or W10 was started. The
protected old Goal was read back paused and was never changed.

- [Result]('''+base+'''files/coordinator/RESULT.md)
- [Frozen statement]('''+base+'''files/math/frozen/packet001/MATHEMATICAL_STATEMENT.md)
- [Complete proof]('''+base+'''files/math/frozen/packet001/PROOF.md)
- [Dependencies]('''+base+'''files/math/frozen/packet001/DEPENDENCIES.md)
- [Independent public report]('''+base+'''files/review/frozen/review001/REPORT.md)
- [Full object index]('''+base+'''INDEX.md)

Every new mathematics path was fetched from the fixed commit as raw bytes
and compared with its immutable payload. MATHEMATICS_RAW_READBACK.json
records the exact paths, lengths and SHA-256 values. This separate terminal
receipt is subsequently published and read back, without mathematical
promotion. No protected ref or local checkout/index was changed.

The first open carrying estimate is the complete source-correlated full-Y
response at the same actual endpoint and xi=-M^-1 g, paying the stated
S/48 consumer with positive finite-remainder reserve. It remains
unpaid. The only recommendation is to park this six-real compensated-collar proof
architecture until a new concrete complete-response budget input exists. This is a strategy decision, not mathematical impossibility.
'''
(T/'FINAL_RECEIPT.md').write_text(text,encoding='utf8')
contract.update(status='CLOSED_CHECKPOINT',closed_at=now(),automatic_next_stage=False,research_dispatch_closed=True,task_commit=pub['commit'])
save(A/'RUN_CONTRACT.json',contract);shutil.copyfile(A/'RUN_CONTRACT.json',T/'FINAL_RUN_CONTRACT.json')
shutil.copyfile(Path(__file__),T/'USED_PREPARE_TERMINAL.py')
rows=[{'source':p.relative_to(A).as_posix(),'logical':'terminal/'+p.name}for p in sorted(T.iterdir())if p.is_file()]
save(P/'PUBLISH_SELECTION.json',{'mathematical_status':'W9_NO_NEW_CARRYING_ESTIMATE; CHECKPOINT; closed after one public review; native registration BLOCKED','files':rows})
print(json.dumps({'status':'TERMINAL_PREPARED_AFTER_MATHEMATICS_READBACK_AND_OWNED_CLOSURE','mathematics_commit':pub['commit'],'terminal_files':len(rows)}))
