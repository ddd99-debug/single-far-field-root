from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1];P=A/'publication';T=A/'terminal'
assert not T.exists() or (T.is_dir() and not any(T.iterdir())), 'Terminal directory has existing artifacts; do not overwrite'
T.mkdir(exist_ok=True)
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
M=P/'snapshots/mathematics_001';math=load(M/'PUBLISHED.json');readback=load(M/'REMOTE_READBACK.json')
assert readback['all_new_paths_raw_equal'] and readback['commit']==math['commit']
process=load(A/'runtime/OWNED_TERMINATION_READBACK.json')
assert process['author_inflight']==0 and process['public_review_inflight']==0 and process['native_registered_verification_inflight']==0
goal=load(A/'runtime/PROTECTED_GOAL_CLOSEOUT_READONLY.json');assert goal['status']=='paused'
status=load(A/'coordinator/STATUS.json')
for src,name in [(M/'PUBLISHED.json','MATHEMATICS_PUBLICATION.json'),(M/'REMOTE_READBACK.json','MATHEMATICS_RAW_READBACK.json'),(A/'runtime/OWNED_TERMINATION_READBACK.json','OWNED_TERMINATION_READBACK.json'),(A/'runtime/PROTECTED_GOAL_CLOSEOUT_READONLY.json','PROTECTED_GOAL_READONLY.json'),(A/'runtime/QUOTA_CLOSEOUT_OBSERVATION.json','QUOTA_OBSERVATION.json')]:
    shutil.copyfile(src,T/name)
receipt={'at':now(),'activation_id':load(A/'RUN_CONTRACT.json')['activation_id'],'T0':'2026-10-26T05:48:55Z','T0_Beijing':'2026-10-26T13:48:55+08:00','fixed_deadline':None,'terminal_verdict':'CHECKPOINT','outcome':'W6_NO_NEW_CARRYING_ESTIMATE','second_half_established':False,'new_native_accepted_facts':0,'public_review_verdict':status['public_independent_verdict'],'native_registration':'BLOCKED_INHERITED_NOT_RETRIED','mathematics_commit':math['commit'],'mathematics_new_paths':len(readback['files']),'mathematics_all_paths_raw_equal':True,'mathematics_readback_sha256':sha((M/'REMOTE_READBACK.json').read_bytes()),'owned_author_inflight':0,'owned_public_review_inflight':0,'owned_native_registered_verification_inflight':0,'owned_watch_created':False,'old_goal_readback':'paused','old_goal_changed':False,'stop_event':'one complete public review returned; scoped finite exploration finished','automatic_next_stage':False,'Pharos_started':False,'Horizon_started':False,'Lean_claim':False,'main_changed':False,'PR91_changed':False,'local_branch_or_index_changed':False,'C064_pushed':False,'canonical_control_changed':False,'quota_reset_action':False,'new_paid_backend':False,'terminal_readback':'Performed after this immutable receipt is published; exact results returned in chat and saved locally, not recursively self-embedded.'}
save(T/'FINAL_RECEIPT.json',receipt)
prefix=A.relative_to(Path('G:/RH_A01_20260908_001/publication')).as_posix()+'/publication/archives/mathematics_001/'
base='https://github.com/ddd99-debug/single-far-field-root/blob/'+math['commit']+'/'+prefix
text='''# W6 terminal receipt\n\nCHECKPOINT / W6_NO_NEW_CARRYING_ESTIMATE. The second half remains unproved, new native accepted facts are zero, and no physical endpoint moved. The public independent verdict is **'''+status['public_independent_verdict']+'''**, within the frozen scope; native registration remains BLOCKED.\n\nAll two author turns and the one independent public review returned completed; their registered native processes and controllers exited. No watch or new Goal was created. The existing protected Goal was read back paused; no Goal mutation was performed. No automatic W7, Pharos job, repair/review loop or next research stage is scheduled.\n\nFixed mathematics and exact evidence:\n\n- [Result]('''+base+'''files/coordinator/RESULT.md)\n- [Frozen statement]('''+base+'''files/math/frozen/packet001/MATHEMATICAL_STATEMENT.md)\n- [Complete proof]('''+base+'''files/math/frozen/packet001/PROOF.md)\n- [Dependencies]('''+base+'''files/math/frozen/packet001/DEPENDENCIES.md)\n- [Public independent review]('''+base+'''files/review/frozen/review001/REPORT.md)\n- [Full mathematics index]('''+base+'''INDEX.md)\n\nEvery new mathematics path was retrieved at the fixed commit as raw bytes and compared with its immutable payload. MATHEMATICS_RAW_READBACK.json carries each path, byte length and SHA-256. This independent terminal receipt is then published and itself read back; its publication is not mathematical promotion.\n\nThe first open arrow is the same actual signed-gain inequality in the result. The only recommendation is a separately authorized +Q collar-flow task; it has not been launched. Unknown physical feasibility remains unknown.\n'''
(T/'FINAL_RECEIPT.md').write_text(text,encoding='utf-8')
contract=load(A/'RUN_CONTRACT.json');contract['status']='CLOSED_CHECKPOINT';contract['closed_at']=now();contract['automatic_next_stage']=False;contract['research_dispatch_closed']=True
save(A/'RUN_CONTRACT.json',contract);shutil.copyfile(A/'RUN_CONTRACT.json',T/'FINAL_RUN_CONTRACT.json')
shutil.copyfile(Path(__file__),T/'USED_PREPARE_TERMINAL.py')
if (P/'TERMINAL_PREPARATION_REPAIR.json').exists():shutil.copyfile(P/'TERMINAL_PREPARATION_REPAIR.json',T/'TERMINAL_PREPARATION_REPAIR.json')
rows=[]
for p in sorted(T.iterdir()):
    if p.is_file():rows.append({'source':p.relative_to(A).as_posix(),'logical':'terminal/'+p.name})
save(P/'PUBLISH_SELECTION.json',{'mathematical_status':'W6_NO_NEW_CARRYING_ESTIMATE; CHECKPOINT; closed after one public review; native registration BLOCKED','files':rows})
print(json.dumps({'status':'TERMINAL_PREPARED_AFTER_MATHEMATICS_READBACK_AND_OWNED_CLOSURE','mathematics_commit':math['commit'],'terminal_files':len(rows)}))
