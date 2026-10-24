from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]
def get(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
now=datetime.now(timezone.utc).isoformat();roles=[]
for role in ['author_001','history_001','history_002','review_001']:
 R=A/'runtime'/role;r=get(R/'RETURN.json');c=get(R/'CLOSE.json');t=get(R/'THREAD_START.json')
 assert r['turn']['status']=='completed' and c['native_exit']==0
 roles.append({'role':role,'thread_id':t['thread_id'],'turn_id':r['turn']['id'],'state':'COMPLETED_AND_NATIVE_EXITED','actual_completed_at':r['at'],'exit_observed_at':c['at'],'model_requested':t['model'],'reasoning_effort':t['reasoningEffort'],'service_tier_requested':t['serviceTier'],'backend_response_attestation':'UNKNOWN'})
obs=get(A/'runtime/OWN_PROCESS_OBSERVATION.json');assert not any(o['pid_present']for o in obs),'Unexpected PID reuse/alive process; inspect ownership without stopping unrelated process'
save(A/'runtime/ROLE_REGISTRY.json',{'at':now,'root':'ARCHIVING_ONLY','owned_roles':roles,'owned_native_model_roles_inflight':0,'owned_native_reviews_inflight':0,'maximum_concurrent_roles_observed_including_root':3,'role_limit':3,'protected_processes_touched':False,'no_new_model_dispatch_authorized_by_closeout':True})
save(A/'runtime/QUOTA_END_OBSERVATION.json',{'at':now,'limitId':'codex','weekly_used_percent':89,'weekly_remaining_percent':11,'window_minutes':10080,'resets_at':1793382127,'observation_source':'codex_app get_usage_limits; filtered fields only','account_shared_delta_is_not_exclusive_task_usage':True,'no_reset_purchase_or_extra_paid_api':True})
p=A/'native/author_001/results/W2/PROOF.md';s=A/'native/author_001/results/W2/STATEMENT.md'
save(A/'reading/ROOT_PERSONAL_RECEIPTS_002.json',{'at':now,'reader':'root coordinator','proof':{'path':p.relative_to(A).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'personally_read_complete_line_intervals':[[1,225],[225,504],[501,796]],'eof':True,'classification':'new W2 full proof, not another historical unique object'},'statement':{'path':s.relative_to(A).as_posix(),'sha256':hashlib.sha256(s.read_bytes()).hexdigest(),'personally_read_complete':True},'mathematical_cross_checks':'complete forward-map derivative constants, compensated sign, t/tau scaling, mixed remainder, all-path absolute rather than u²-normalized leakage, real conormal and Jacobian, geometry/residual reserves, both endpoint factors, r=0, and W3 budget boundary','independent_reviewer_is_separate':True,'new_historical_unique_count':0})
with(A/'runtime/PREMODEL_SETUP_CORRECTIONS.md').open('a',encoding='utf8')as f:f.write('\nThe non-model historical reconciliation first used an unrecognized Python encoding alias utf8-sig, then a platform-default read_text encoding on UTF-8 JSONL. Both failed before ledger mutation and were corrected to explicit UTF-8; existing source bytes and reading claims were unchanged.\n')
print(json.dumps({'owned_model_inflight':0,'owned_review_inflight':0,'owned_pids_present':0,'archive_pending':True}))
