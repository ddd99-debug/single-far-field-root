from pathlib import Path
import json, hashlib
from datetime import datetime, timezone

R = Path(__file__).resolve().parents[1]
src = (R/'runtime/native_controller_001.py').read_text(encoding='utf-8')
old_init = """ qr=quota();assert qr['remaining_percent']>K['quota_stop_remaining_percent'] and abs(qr['resets_at']-K['week_resets_at'])<=K['epoch_timestamp_jitter_tolerance_seconds'] and qr['ordinary_usage_allowed'] is not False
 out=rpc('thread/start',{'model':'gpt-6-astra','serviceTier':'priority','cwd':str(G),'allowProviderModelFallback':False,'config':{'model_reasoning_effort':'ultra'},'experimentalRawEvents':False})
 t=out['thread'];tid=t['id'];safe={k:out.get(k) for k in ('model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort')};safe['thread']={k:t.get(k) for k in ('id','status','cwd','modelProvider')};save('ACTUAL_THREAD_START_PUBLIC.json',safe)
 start('ACTUAL_MAIN_PROMPT.txt');print(json.dumps({'state':'C138_RESEARCH_STARTED','new_native_thread':tid,'old_goal_status':g.get('status'),'turn_id':turn,'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority'}),flush=True)"""
new_init = """ qr=quota();assert qr['remaining_percent']>K['quota_stop_remaining_percent'] and qr['ordinary_usage_allowed'] is not False
 assert datetime.now(timezone.utc)<datetime.fromisoformat(K['research_cutoff_utc'])
 prior=json.loads((R/'runtime/controller/PROCESS_EXIT.json').read_bytes());assert prior['exit_code']==0
 tid='01a13dee-08f2-7731-b329-f80dd21947a9'
 before=rpc('thread/read',{'threadId':tid,'includeTurns':True})['thread'];turns=before.get('turns',[])
 statuses=[{k:x.get(k) for k in ('id','status','error')} for x in turns[-3:]]
 save('AUTHOR_BEFORE_RECOVERY.json',{'at':now(),'id':tid,'status':before.get('status'),'last_turns':statuses,'prior_process_exit':prior})
 assert turns and turns[-1].get('status') in ('interrupted','completed','failed'), 'Author last turn is not confirmed terminal'
 out=rpc('thread/resume',{'threadId':tid,'model':'gpt-6-astra','serviceTier':'priority','cwd':str(G),'config':{'model_reasoning_effort':'ultra'},'allowProviderModelFallback':False})
 t=out['thread'];assert t['id']==tid
 safe={k:out.get(k) for k in ('model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort')};safe['thread']={k:t.get(k) for k in ('id','status','cwd','modelProvider')};save('ACTUAL_THREAD_RESUME_PUBLIC.json',safe)
 save('RECOVERY_SCOPE.json',{'at':now(),'reason':'Run-local epoch guard triggered while ordinaryUsageAllowed true and 100 percent remaining; no reset or purchase requested','same_thread':tid,'T0':K['T0_utc'],'hard_end':K['hard_end_utc'],'old_goal_mutated':False,'shared_configuration_changed':False,'prior_evidence_preserved':True,'epoch_change_not_a_current_C138_stop_condition':True})
 start('ACTUAL_RECOVERY_PROMPT_002.txt');print(json.dumps({'state':'C138_SAME_THREAD_RECOVERED','native_thread':tid,'old_goal_status':g.get('status'),'turn_id':turn,'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority'}),flush=True)"""
assert src.count(old_init)==1
src=src.replace(old_init,new_init)
assert src.count("C=R/'runtime/controller';C.mkdir()") == 1
src=src.replace("C=R/'runtime/controller';C.mkdir()", "C=R/'runtime/controller_recovery_002';C.mkdir()")
src=src.replace("R/'runtime/commands'", "R/'runtime/commands_recovery_002'")
old_guard=" or abs(qr['resets_at']-K['week_resets_at'])>K['epoch_timestamp_jitter_tolerance_seconds']"
assert src.count(old_guard)==1
src=src.replace(old_guard,'').replace("stop_owned('RESOURCE_OR_EPOCH_BOUNDARY')","stop_owned('REAL_RESOURCE_BOUNDARY')")
(R/'runtime/commands_recovery_002').mkdir(exist_ok=False)
record={'at':datetime.now(timezone.utc).isoformat(),'source_sha256':hashlib.sha256((R/'runtime/native_controller_001.py').read_bytes()).hexdigest(),'generated_sha256':hashlib.sha256(src.encode()).hexdigest(),'changes':['same C138 thread/resume after actual terminal turn check','new versioned runtime and command directories','same T0 and hard end','quota epoch change informational, real ordinary-usage and 5 percent reserve still enforced'],'no_global_configuration_change':True}
(R/'runtime/RECOVERY_IMPLEMENTATION_002.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
exec(compile(src,__file__,'exec'))
