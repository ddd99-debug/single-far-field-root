from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json,hashlib,re
A=Path(__file__).resolve().parents[1];R=A/'runtime';P=A/'coordinator/review_packet_001'
now=lambda:datetime.now(timezone.utc).isoformat();sha=lambda b:hashlib.sha256(b).hexdigest()
def sv(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
sp=importlib.util.spec_from_file_location('owned_process_identity',R/'goal_resource_guard_003.py');g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g)
rows=[]
for role in ['author_001','history_001','history_002']:
 c=json.loads((R/role/'CLOSE.json').read_bytes());start=json.loads((R/role/'PROCESS_START.json').read_bytes())
 assert c['native_return_observed'] and c['native_exit']==0
 rows.append({'role':role,'thread_id':c['thread_id'],'turn_id':c['turn_id'],'native_return_observed':True,'native_exit':0,'controller_pid':start['controller_pid'],'native_pid':start['native_pid'],'controller_pid_current_creation':g.process_time(start['controller_pid']),'native_pid_current_creation':g.process_time(start['native_pid']),'close_evidence':str((R/role/'CLOSE.json').relative_to(A))})
public=json.loads((P/'PUBLIC_RESPONSE_EVIDENCE.json').read_bytes());assert public['turn']['status']=='completed'
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
for role in reg['roles']:
 if role['role']=='history_reader':role['state']='completed'
 if role.get('id')=='verifier001':
  role['state']='completed_public_response_registration_blocked';role['thread_id']=public['thread']['id'];role['turn_id']=public['turn']['id']
 for p in role.get('owned_processes',[]):
  p['current_creation_time_100ns']=g.process_time(p['pid']);p['same_owned_process_still_live']=p['current_creation_time_100ns']==p['creation_time_100ns'];assert not p['same_owned_process_still_live']
reg.update(at=now(),native_verifications_inflight=0,active_native_models=0,closure_evidence='coordinator/review_packet_001/PUBLIC_RESPONSE_EVIDENCE.json; own job process identities')
sv(R/'ROLE_REGISTRY.json',reg)
sv(R/'OWNED_CLOSEOUT_OBSERVATION.json',{'at':now(),'roles':rows,'verifier_turn_status':public['turn']['status'],'verifier_completedAt':public['turn']['completedAt'],'native_inflight':0,'provider_turn_completion_observed':True,'native_registration':'BLOCKED_BY_APPROVAL_POLICY','old_failure_unknown_marker_preserved':True,'other_project_processes_managed':0,'signals_sent':0})
usage=[]
for role in ['author_001','history_001','history_002']:
 u=json.loads((R/role/'TOKEN_USAGE.json').read_bytes())['params']['tokenUsage']['total'];usage.append({'role':role,**u,'uncachedInputTokens':u['inputTokens']-u['cachedInputTokens'],'source':f'runtime/{role}/TOKEN_USAGE.json'})
rollout=Path('C:/Users/dell/.codex/sessions/2026/10/24/rollout-2026-10-24T13-54-22-01a16c79-7610-7db1-8947-2fa4a98197f5.jsonl')
last=None
if rollout.exists():
 for line in rollout.read_text(encoding='utf8').splitlines():
  x=json.loads(line);p=x.get('payload',{})
  if x.get('type')=='event_msg' and p.get('type')=='token_count' and p.get('info'):last={'timestamp':x.get('timestamp'),'info':p['info']}
if last:
 sv(R/'NATIVE_VERIFIER_TOKEN_USAGE.json',{'source_thread_id':public['thread']['id'],'only_token_metadata_extracted':True,**last})
 u=last['info']['total_token_usage'];usage.append({'role':'native_verifier001','totalTokens':u['total_tokens'],'inputTokens':u['input_tokens'],'cachedInputTokens':u.get('cached_input_tokens',0),'uncachedInputTokens':u['input_tokens']-u.get('cached_input_tokens',0),'outputTokens':u['output_tokens'],'reasoningOutputTokens':u.get('reasoning_output_tokens'),'source':'runtime/NATIVE_VERIFIER_TOKEN_USAGE.json'})
else:usage.append({'role':'native_verifier001','split':'UNKNOWN','literal_CLI_tokens_used':201546})
keys=['totalTokens','inputTokens','cachedInputTokens','uncachedInputTokens','outputTokens']
sv(R/'USAGE_REPORT.json',{'at':now(),'roles':usage,'known_native_sum':{k:sum(x.get(k,0) for x in usage) for k in keys},'root_usage':'UNKNOWN','money':'UNKNOWN','quota_shared_not_project_attribution':True,'cached_tokens_not_zero_cost':True,'tokens_not_new_reading_bytes':True,'author_jobs':1,'archive_batches':2,'formal_native_model_requests':1,'pre_model_environment_failures':1,'max_active_roles_including_root':3})
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());K.update(status='CHECKPOINT_ARCHIVING',native_verification_calls=1,author_jobs_started=1,history_batches_completed=2,active_native_models=0,native_inflight=0,review_registration='BLOCKED_BY_APPROVAL_POLICY',public_math_review='correct',new_native_registered_acceptance=False);sv(A/'RUN_CONTRACT.json',K)
print(json.dumps({'closed_native_roles':4,'inflight':0,'public_review':'correct','registration':'blocked','usage':json.loads((R/'USAGE_REPORT.json').read_bytes())['known_native_sum']}))
