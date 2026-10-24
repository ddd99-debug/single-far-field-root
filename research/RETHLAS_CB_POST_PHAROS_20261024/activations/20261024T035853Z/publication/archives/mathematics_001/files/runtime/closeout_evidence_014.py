from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,hashlib,collections
A=Path(__file__).resolve().parents[1];R=A/'runtime';now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
roles=[];totals=collections.Counter();owned=[]
for name in ['reader_A','reader_B','reader_A_staged_002','reader_B_staged_002']:
 d=R/name;start=json.loads((d/'PROCESS_START.json').read_text(encoding='utf8'));ret=json.loads((d/'RETURN.json').read_text(encoding='utf8'));close=json.loads((d/'CLOSE.json').read_text(encoding='utf8'));thread=json.loads((d/'THREAD_START.json').read_text(encoding='utf8'));gate=json.loads((d/'CAPABILITY_GATE.json').read_text(encoding='utf8'));use=json.loads((d/'TOKEN_USAGE.json').read_text(encoding='utf8'))
 assert ret['turn']['status']=='completed'and close['native_return_observed']and close['native_exit']==0
 roles.append({'role':name,'kind':'READING_NOT_AUTHOR_OR_VERIFIER','thread_id':thread['thread_id'],'requested_model':gate['model'],'requested_effort':gate['effort'],'effective_local_config_verified':True,'provider_response_model_attestation':'UNKNOWN','fallback_seen':False,'result_status':ret['turn']['status'],'closed_at':close['at'],'native_exit':0,'state':'CLOSED','native_proof_requests':0,'read_count':9 if name=='reader_A_staged_002'else 8 if name=='reader_B_staged_002'else 0,'evidence_dir':'runtime/'+name})
 totals.update(use['params']['tokenUsage']['total'])
 for key in ['controller_pid','native_pid']:owned.append({'role':name,'kind':key,'pid':start[key],'started_at':start['at']})
 pid_list=','.join(str(x['pid'])for x in owned)
cmd='$ids=@('+pid_list+'); $r=@(Get-CimInstance Win32_Process | Where-Object {$ids -contains $_.ProcessId} | Select-Object ProcessId,ParentProcessId,CreationDate,Name,CommandLine); ConvertTo-Json -InputObject $r -Depth 5 -Compress'
observed=json.loads(subprocess.check_output(['pwsh','-NoProfile','-Command',cmd],text=True,encoding='utf8')or'[]')
if not isinstance(observed,list):observed=[observed]
# No process is stopped here. A reused PID is not treated as owned.
save(R/'OWNED_PROCESS_FINAL_OBSERVATION.json',{'at':now(),'registered_processes':owned,'currently_visible_at_registered_pids':observed,'owned_native_returns_complete':True,'native_verifications_inflight':0,'process_stop_requests':0,'scope':'Only registered PIDs inspected; no cross-project process management'})
save(R/'ROLE_REGISTRY.json',{'at':now(),'activation_id':'RETHLAS_CB_POST_PHAROS_20261024_20261024T035853Z','coordinator':'root current chat','peak_simultaneous_model_roles_observed':3,'max_allowed':3,'native_verifications_inflight':0,'reading_roles':roles,'active_readers':0,'active_authors':0,'active_verifiers':0,'new_goal_created':False})
save(R/'USAGE_SUMMARY.json',{'at':now(),'native_reader_totals':dict(totals),'native_calls_including_failed_input_attempts':4,'source_contents_fully_read':23,'includes_repeated_cached_input':True,'coordinator_token_usage':'UNKNOWN','account_usage_snapshots':[{'at_approx':'2026-10-24T04:00Z','weekly_used_percent':34},{'at_approx':'2026-10-24T04:29Z','weekly_used_percent':43}],'account_usage_shared_other_work_not_attributed':True,'context_overflow_error_seen':False,'quota_exhaustion_seen':False,'purchases':0,'reset_operations':0,'money_cost':'UNKNOWN'})
k=json.loads((A/'RUN_CONTRACT.json').read_text(encoding='utf8'));k.update({'status':'CHECKPOINT_READ_INCOMPLETE','read_gate_complete':False,'author_jobs_started':0,'native_verification_calls':0,'autocontinuation':False});save(A/'RUN_CONTRACT.json',k)
print(json.dumps({'owned_pids_visible':len(observed),'role_statuses':{x['role']:x['state']for x in roles},'native_token_totals':dict(totals)}))
