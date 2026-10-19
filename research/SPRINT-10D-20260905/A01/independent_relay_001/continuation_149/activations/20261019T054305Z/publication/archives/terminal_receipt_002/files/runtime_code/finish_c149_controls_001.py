"""After fixed final publication, close only the C149 nonmodel archiver and record facts."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,time,os
from hard_stop_watchdog import process_time
R=Path('\\\\?\\'+str(Path(__file__).resolve().parents[1]));P=R/'publication';M=R/'native/generation/results/c149'
now=lambda:datetime.now(timezone.utc).isoformat()
get=lambda p:json.loads(p.read_bytes())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def atomic(p,x):
    tmp=p.with_name(p.name+'.c149tmp')
    tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(tmp,p)
last=get(P/'LAST_PUBLICATION.json');readback=get(Path(last['readback_file']))
assert readback['head']==last['head'] and readback['remote_all_bytes_equal']
assert readback['prefix'].endswith('/final_002/')
assert readback['local_head_index_branch_policy_preserved'] and readback['PR91_preserved'] and readback['C064_absent']
reg=get(R/'runtime/ROLE_REGISTRY.json')
assert reg['native_verifications_inflight']==0 and all(x['state'] in ('completed','stopped') for x in reg['roles'])
for x in reg['roles']:
    for v in x['owned_processes']:assert process_time(v['pid'])!=v['creation_time_100ns']
wd=get(R/'runtime/watchdog/READY.json');assert process_time(wd['pid'])!=wd['creation_time_100ns']
ack={'at':now(),'activation_id':reg['activation_id'],'head':last['head'],'readback_file':last['readback_file'],'readback_sha256':sha(Path(last['readback_file'])),'remote_all_bytes_equal':True,'native_work_closed':True,'main_verdict':'CHECKPOINT','model_calls':0,'no_successor':True}
assert not (P/'FINAL_ARCHIVE_DONE.json').exists(),'Final acknowledgement already exists; inspect before any repetition'
atomic(P/'FINAL_ARCHIVE_DONE.json',ack)
ad=R/'runtime/deadline_archive';ready=get(ad/'READY.json');closed=None;end=time.monotonic()+30
while time.monotonic()<end:
    try:
        x=get(ad/'CLOSED.json')
        if process_time(ready['pid'])!=ready['creation_time_100ns']:closed=x;break
    except (OSError,json.JSONDecodeError):pass
    time.sleep(.25)
assert closed is not None,'Own nonmodel archiver terminal state pending; no new model may start'
k=get(R/'RUN_CONTRACT.json');k.update({'status':'CLOSED_CHECKPOINT','actual_nonmodel_controls_closed_at':now(),'no_auto_resume':True})
atomic(R/'RUN_CONTRACT.json',k)
receipt={'at':now(),'activation_id':reg['activation_id'],'mathematical_verdict':'CHECKPOINT','original_T0_utc':k['T0_utc'],'original_hard_end_utc':k['hard_end_utc'],'clock_reset':False,'author_final_turn_completed':get(R/'runtime/controller/MAIN_LAST_RETURN.json'),'native_stop':get(R/'runtime/controller/STOP_EVIDENCE.json'),'own_native_app_server_exit':get(R/'runtime/controller/PROCESS_EXIT.json'),'native_verifications_inflight':0,'all_registered_native_model_processes_closed':True,'watchdog_status':'EXITED_WITH_CLOSE_SIGNAL_JSON_ERROR_AFTER_NATIVE_WORK_CLOSED; exact evidence in FINAL_PROCESS_STATE.json and hard_stop/WATCHDOG_CLOSE_STDERR.txt','watchdog_restarted':False,'nonmodel_archiver_close':closed,'nonmodel_archiver_same_owned_process_alive':False,'old_goal_final_readonly':get(R/'runtime/OLD_GOAL_FINAL_READONLY.json'),'math_commit':last['head'],'math_commit_readback_sha256':sha(Path(last['readback_file'])),'new_math_snapshot_paths_readback':len(readback['files']),'remote_all_bytes_equal':True,'protected_objects':{k:readback[k] for k in ['local_head_index_branch_policy_preserved','PR91_preserved','C064_absent','private_exclusions_preserved','exact_additions_only','Goal_mutations']},'task_goal_created_or_restored':False,'all_old_frozen_proof_bytes_unchanged':True,'no_C150_or_other_project_action':True,'provider_internal_cancellation':'UNKNOWN','last_account_quota_observation':get(R/'runtime/controller/READONLY_FINAL_BINDING.json')['quota_observed'],'publication_scope':'Private own author branch only; terminal receipt will be separately committed and read back','mathematical_promotion_from_archive':False}
atomic(M/'FINAL_OPERATIONAL_RECEIPT.json',receipt)
print(json.dumps({'C149_terminal':'CLOSED_CHECKPOINT','math_commit':last['head'],'readback_paths':len(readback['files']),'own_native_model_processes_alive':0,'native_review_inflight':0,'own_nonmodel_controls_alive':0,'old_goal_status':receipt['old_goal_final_readonly']['status'],'watchdog_normal_exit':False,'shared_services_touched':False}))
