from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json,hashlib,subprocess
A=Path(__file__).resolve().parents[1];P=A/'publication';T=A/'terminal';T.mkdir(exist_ok=False)
now=lambda:datetime.now(timezone.utc).isoformat()
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
s=importlib.util.spec_from_file_location('post_pharos_publish',P/'archive_post_pharos_001.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
D=P/'snapshots/mathematics_001';pub=load(D/'PUBLISHED.json');read=load(D/'REMOTE_READBACK.json')
assert read['all_new_paths_raw_equal']and read['commit']==pub['commit']
m.ch.OP=P/'terminal_preflight_http';m.ch.OP.mkdir(exist_ok=True);m.ch.WRITE=False
start=load(A/'runtime/START_GUARD.json')
guard={'at':now(),'local':m.repo_local(),'main':m.remote_ref('main')['object']['sha'],'pr91':m.ch.api('pulls/91')['head']['sha'],'own_branch_head':m.remote_ref(m.BRANCH)['object']['sha']}
assert guard['local']==start['local']and guard['main']==start['main']and guard['pr91']==start['pr91']
assert guard['own_branch_head']==pub['commit']
save(T/'PROTECTION_FINAL_CHECK.json',guard)
for src,name in [(D/'PUBLISHED.json','MATHEMATICS_PUBLICATION.json'),(D/'REMOTE_READBACK.json','MATHEMATICS_REMOTE_READBACK.json'),(A/'runtime/PROTECTED_GOALS_READONLY.json','PROTECTED_GOALS_READONLY.json'),(A/'runtime/OWNED_PROCESS_FINAL_OBSERVATION.json','OWNED_PROCESS_FINAL_OBSERVATION.json'),(A/'runtime/ROLE_REGISTRY.json','ROLE_REGISTRY.json'),(A/'runtime/USAGE_SUMMARY.json','USAGE_SUMMARY.json')]:
 (T/name).write_bytes(src.read_bytes())
for name in ['OWNED_GOALS_READONLY.json','OWNED_GOAL_PREPARATION_ERROR.txt','prepare_owned_goal_readback_018.py','read_owned_goals_018.py','FINAL_USAGE_SNAPSHOT.json']:
 (T/name).write_bytes((A/'runtime'/name).read_bytes())
counts=load(A/'reading/READ_COMPLETION_COUNTS.json');proc=load(T/'OWNED_PROCESS_FINAL_OBSERVATION.json')
assert not proc['currently_visible_at_registered_pids']
base='https://github.com/ddd99-debug/single-far-field-root/blob/'+pub['commit']+'/'+m.PREFIX+'mathematics_001/'
out={'at':now(),'activation_id':m.K['activation_id'],'terminal_status':'CHECKPOINT','stage_outcome':'READ_INCOMPLETE','stage_closed':True,'delivery_complete_for_checkpoint':True,'user_requested_full_task_complete':False,'mathematics_commit':pub['commit'],'mathematics_parent':pub['parent'],'branch':m.BRANCH,'new_paths_raw_readback_verified':len(read['files']),'mathematics_readback_sha256':hashlib.sha256((D/'REMOTE_READBACK.json').read_bytes()).hexdigest(),'result_url':base+'files/RESULT.md','object_index_url':base+'INDEX.md','read_completion_url':base+'files/reading/FULL_READ_COMPLETION.md','acceptance_url':base+'files/ACCEPTANCE.json','full_read_complete':False,'read_counts':counts,'new_accepted_math':[],'native_proof_requests':0,'native_verification_inflight':0,'owned_reading_processes_inflight':0,'original_goals_modified':False,'new_goal_created':False,'next_batch_started':False,'first_execution_gap':'The complete fixed corpus and all carrying dependencies have not yet been fully read.','first_planned_math_arrow':'On the same frozen first output, the new W1 actual threshold and useful W2 physical implementation remain NOT_EVALUATED.','unique_next_decision':'Complete the precise unread corpus in bounded receipt-backed reading batches before W1; no automatic continuation from this receipt.','protection_check':'PROTECTION_FINAL_CHECK.json','receipt_itself_requires_subsequent_raw_readback':True}
save(T/'FINAL_RECEIPT.json',out)
save(T/'DEVICE_AND_GOAL_SCOPE.json',{'reading_roles_host':'Both reader_A and reader_B ran on the same currently authorized local Windows host; the role letters do not attest different devices.','remote_Device_B_used':False,'new_independent_mathematical_verifier_used':False,'backend_response_model_attestation':'UNKNOWN; request/effective local config was gpt-6-astra / ultra','protected_Rethlas_goals':'Actual readonly status responses in PROTECTED_GOALS_READONLY.json','Pharos_live_goal_state':'UNKNOWN_NOT_INSPECTED_OR_MODIFIED','Pharos_archived_pause_state':'ALL_PHAROS_PAUSED is historical evidence at the immutable corpus commit, not a new live-state query.'})
txt=f'''# Final receipt — CHECKPOINT / READ_INCOMPLETE

The user-requested complete reading plus W1–W3 research is **not complete**. This is a delivered reading checkpoint with no new theorem, no new native mathematical acceptance, no new physical state, and no general CB solution.

Mathematical/reading archive: `{pub['commit']}` on `{m.BRANCH}`. All {len(read['files'])} newly uploaded paths were fetched from that fixed commit as raw bytes and matched local size/SHA-256 exactly. The complete per-path record is MATHEMATICS_REMOTE_READBACK.json. Publication is not mathematical acceptance.

Actual reading: 23 unique contents / 599,286 bytes / 254 logical aliases. Remaining: 22,316 unique unread/unclassified contents, 37,907 logical paths. All 38,161 original logical source bytes were hash-checked, but this is not a semantic-reading claim. Both finite readers returned at self-reported context-reserve boundaries; there was no observed hard context-overflow or quota exhaustion. No impossibility of further batches is asserted.

Historical ac6 and a29 correct returns retain only their exact finite-step and conditional-price scopes. The later transport wrong remains preserved. Current independent proof calls: zero. Horizon and Lean: NOT_RUN. Original problem and T_QN remain UNRESOLVED.

The two protected old Goals were read-only observed paused. C157/C158 Goal statuses were only read. No Goal was resumed or changed. All four owned native reading attempts returned; no registered owned process was visible in the final check and native verification in flight is zero. No other project was stopped or modified.

The original local author branch, HEAD and index, remote main and PR91 remain as in the start guard. No canonical/control, C064 or frozen source was modified; no force push, merge, issue/PR comment, account/config change or purchase occurred.

First execution gap: finish the exact all-corpus reading gate. First planned mathematical arrow remains the actual same-state threshold and the useful full-cost physical correction, neither evaluated here. Unique next decision: finish the unread corpus before W1, only in a subsequently authorized continuation; this receipt schedules none.

Links: [Result]({out['result_url']}), [full object index]({out['object_index_url']}), [reading coverage]({out['read_completion_url']}), [accurate acceptance status]({out['acceptance_url']}). This independent receipt must itself be committed and raw-read back; its own commit cannot truthfully be prefilled here.
'''
(T/'FINAL_RECEIPT.md').write_text(txt,encoding='utf8')
files=[{'source':p.relative_to(A).as_posix(),'logical':p.relative_to(A).as_posix()}for p in sorted(T.rglob('*'))if p.is_file()]
files.append({'source':'publication/prepare_terminal_receipt_017.py','logical':'publication/prepare_terminal_receipt_017.py'})
save(P/'PUBLISH_SELECTION.json',{'mathematical_status':'CHECKPOINT / READ_INCOMPLETE / FINAL_RECEIPT','verdict':'CHECKPOINT','files':files})
print(json.dumps({'math_commit':pub['commit'],'receipt_files':len(files),'guard_match':True,'all_math_paths_raw_equal':True}))
