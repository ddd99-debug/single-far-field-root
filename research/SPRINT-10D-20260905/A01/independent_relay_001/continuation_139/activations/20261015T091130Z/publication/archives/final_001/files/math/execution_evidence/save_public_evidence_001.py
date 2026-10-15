from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c139';sha=lambda b:hashlib.sha256(b).hexdigest()
def save(n,v):(M/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
P=M/'prompt_lineage';P.mkdir(exist_ok=True)
for n in ['TASK.md','CANDIDATE.md','CHECKSUMS.sha256']:shutil.copyfile(A/'inputs/task'/n,P/n)
shutil.copyfile(A/'ACTUAL_MAIN_PROMPT.txt',P/'ACTUAL_MAIN_PROMPT.txt')
for n in ['RUN_REGISTRATION.json','RUN_CONTRACT.json','INPUT_BINDING.json','SOURCE_BINDINGS.json']:shutil.copyfile(A/n,M/n)
for n in ['PREFLIGHT_NATIVE_STATE.json','COLLISION_RESOLUTION.json','ENVIRONMENT_STATUS.json','VERIFIER_HEALTH.json','REMOTE_MATCHING_REFS.json']:
 shutil.copyfile(A/'runtime'/n,M/n)
shutil.copyfile(A/'runtime/HORIZON_DOCTOR.log',M/'HORIZON_DOCTOR.log')
start=json.loads((A/'runtime/controller/ACTUAL_THREAD_START_PUBLIC.json').read_bytes())
source=json.loads((A/'SOURCE_BINDINGS.json').read_bytes());files=[]
for row in source['sources']:
 files.append({**row,'fixed_link':'https://github.com/ddd99-debug/single-far-field-root/blob/'+row['ref']+'/'+row['path'],'local_copy_exists':(A/'inputs/prior'/row['local_name']).is_file()})
save('DEPENDENCY_SOURCE_INDEX.json',{'at':datetime.now(timezone.utc).isoformat(),'files':files,'historical_acceptance_unchanged':True,'old_source_proofs_not_promoted':True})
save('ROLE_RECORD.json',{'coordinator':'current Codex outer task','native_author':start,'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority','active_role_cap':3,'native_inflight_cap':1,'helper_created':False,'new_goal_created':False,'old_goal_resumed':False,'backend_attestation':'UNKNOWN beyond exposed request/config metadata'})
save('TASK_RESULT_MAP.json',{'task_ref':'fb16b16cb477af7b3b014645a8fc3a9da5345b0e','input_binding':'INPUT_BINDING.json','actual_dispatch':'prompt_lineage/ACTUAL_MAIN_PROMPT.txt','task':'prompt_lineage/TASK.md','candidate':'prompt_lineage/CANDIDATE.md','objects':['STATEMENT.md','PROOF.md','DEPENDENCIES.md','SCOPE_DELTA.md','AUTHOR_AUDIT.md'],'native_review':'review_001/REQUEST_BINDING.json and ACTUAL_RESPONSE.json if actually returned','historical_text_not_live_instructions':True,'review_is_not_blind_discovery':True,'no_C140':True})
save('HORIZON_STATE.json',{'doctor_exit':0,'allow_launch_tasks':False,'allow_launch_runs':False,'max_parallel_sessions':0,'Horizon_started':False,'Lean_proof_claimed':False,'permission_bypass':False,'evidence':'HORIZON_DOCTOR.log'})
print('Public source, prompt and role records saved; no publication or mathematical acceptance implied.')
