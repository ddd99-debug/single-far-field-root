"""Finish only registered C150 controls after a successful fixed mathematical archive."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,ctypes,json,os,time
from ctypes import wintypes
A=Path(__file__).resolve().parents[1];R=A/'runtime';P=A/'publication'
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
    assert not p.exists(),str(p)
    t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
ap=argparse.ArgumentParser();ap.add_argument('--math-label',required=True);a=ap.parse_args()
readback=P/'snapshots'/a.math_label/'REMOTE_READBACK.json'
rb=json.loads(readback.read_bytes());last=json.loads((P/'LAST_PUBLICATION.json').read_bytes())
assert str(last['readback_file']).replace('\\','/').split('/')[-2]==a.math_label
assert rb['head']==last['head'] and rb['remote_all_bytes_equal'] is True
assert rb['local_head_index_branch_policy_preserved'] is True
assert rb['PR91_preserved'] is True and rb['C064_absent'] is True
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight']==0
assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])
assert (R/'controller/STOP_EVIDENCE.json').exists()
old=json.loads((R/'OLD_GOAL_FINAL_READONLY.json').read_bytes());assert old['status']=='paused'
save(P/'FINAL_ARCHIVE_DONE.json',{'at':now(),'generator':'NONMODEL','activation_id':'C150_20261019T102211Z','head':last['head'],'readback_file':str(readback),'model_calls':0,'mathematical_status':'CHECKPOINT','provider_internal_state':'UNKNOWN; only local registered processes are inspected'})
save(R/'WATCHDOG_CLOSE.json',{'at':now(),'activation_id':'C150_20261019T102211Z','reason':'Evidence-based CHECKPOINT; mathematical fixed archive and per-path readback complete; all registered model roles terminal'})
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
k.GetProcessTimes.argtypes=[wintypes.HANDLE,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p]
k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)]
k.CloseHandle.argtypes=[wintypes.HANDLE]
def inspect(p):
    h=k.OpenProcess(0x1000,False,p['pid'])
    out={x:p[x] for x in ('pid','creation_time_100ns','kind') if x in p}
    if not h:
        err=ctypes.get_last_error();return {**out,'state':'NOT_PRESENT' if err in (87,1168) else 'UNKNOWN_QUERY_FAILURE','windows_error':err}
    try:
        t=[ctypes.c_uint64() for _ in range(4)];code=wintypes.DWORD()
        if not k.GetProcessTimes(h,*[ctypes.byref(x) for x in t]) or not k.GetExitCodeProcess(h,ctypes.byref(code)):
            return {**out,'state':'UNKNOWN_QUERY_FAILURE','windows_error':ctypes.get_last_error()}
        if t[0].value!=p['creation_time_100ns']:return {**out,'state':'PID_REUSED_NOT_OWNED','observed_creation_100ns':t[0].value,'no_action':True}
        return {**out,'state':'RUNNING' if code.value==259 else 'EXITED','exit_code':code.value}
    finally:k.CloseHandle(h)
owned=[]
for role in reg['roles']:
    for p in role.get('owned_processes',[]):owned.append({**p,'role':role['role']})
owned+=json.loads((R/'OWNED_CONTROLS_LAUNCH.json').read_bytes())['processes']
ro=json.loads((R/'controller/READONLY_HELPER_START.json').read_bytes())
owned += [{'pid':ro['helper_pid'],'creation_time_100ns':ro['helper_creation_100ns'],'kind':'final_readonly_helper'},{'pid':ro['child_pid'],'creation_time_100ns':ro['child_creation_100ns'],'kind':'final_readonly_app_server'}]
end=time.monotonic()+45
while True:
    observed=[inspect(p) for p in owned]
    closed=(R/'watchdog/CLOSED.json').exists() and (R/'deadline_archive/CLOSED.json').exists()
    if closed and all(p['state'] not in ('RUNNING','UNKNOWN_QUERY_FAILURE') for p in observed):break
    if time.monotonic()>=end:break
    time.sleep(.5)
all_closed=closed and all(p['state'] not in ('RUNNING','UNKNOWN_QUERY_FAILURE') for p in observed)
record={'at':now(),'activation_id':'C150_20261019T102211Z','math_commit':last['head'],'math_readback_file':str(readback),'registered_roles':[{k:r.get(k) for k in ('role','state','thread_id','native_run_id')} for r in reg['roles']],'native_verifications_inflight':0,'process_observations':observed,'all_registered_owned_processes_not_running':all_closed,'watchdog_closed_record':(R/'watchdog/CLOSED.json').exists(),'deadline_archiver_closed_record':(R/'deadline_archive/CLOSED.json').exists(),'old_goal_status':old['status'],'old_goal_mutations':0,'unowned_processes_managed':0,'model_calls':0,'provider_internal_cancellation':'UNKNOWN; no claim of server internals','no_next_round':True}
save(R/'FINAL_PROCESS_STATE.json',record)
contract=json.loads((A/'RUN_CONTRACT.json').read_bytes());contract['status']='CLOSED_CHECKPOINT' if all_closed else 'CHECKPOINT_CLOSEOUT_UNKNOWN';contract['closed_observation_utc']=record['at'];contract['mathematical_verdict']='CHECKPOINT';contract['original_clock_preserved']=True
t=A/'RUN_CONTRACT.json.tmp';t.write_text(json.dumps(contract,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,A/'RUN_CONTRACT.json')
save(R/'FINAL_OPERATIONAL_RECEIPT.json',{'at':now(),'activation_id':'C150_20261019T102211Z','verdict':'CHECKPOINT','math_commit':last['head'],'math_readback_file':str(readback),'local_processes_closed':all_closed,'old_goal_status':old['status'],'author_turn_completed':json.loads((R/'controller/MAIN_LAST_RETURN.json').read_bytes())['turn']['status'],'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_service_tier':'priority','backend_attestation':'UNKNOWN','T0_utc':contract['T0_utc'],'hard_end_utc':contract['hard_end_utc'],'no_clock_reset':True,'no_next_round':True,'readback_not_self_referential':'This receipt is published in a subsequent commit; its own commit is not claimed inside itself.'})
print(json.dumps({'all_registered_owned_processes_not_running':all_closed,'old_goal':old['status'],'math_commit':last['head'],'process_observations':observed}))
