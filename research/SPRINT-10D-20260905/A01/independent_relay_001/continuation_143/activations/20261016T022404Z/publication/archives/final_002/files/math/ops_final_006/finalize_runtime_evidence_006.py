from pathlib import Path
from datetime import datetime,timezone
import ctypes,json,hashlib
from ctypes import wintypes
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1]; R=A/'runtime'; M=A/'native/generation/results/c143'
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight']==0
assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])
probe=R/'controller_recovery_probe_final_005'
author=json.loads((probe/'AUTHOR_READONLY_STATUS.json').read_bytes());old=json.loads((probe/'OLD_GOAL_READONLY.json').read_bytes());quota=json.loads((probe/'QUOTA_READONLY.json').read_bytes())
assert author['last_turns'][-1]['status']=='completed' and old['status']=='paused'
assert old['updatedAt']==1791867589 and old['objective_sha256']=='0a5b8c18df2c9da87fc3b4b908d10eb382f33cc0b1aab72e85cd898d4bb2b109'
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
rows=[]
for role in reg['roles']:
 for p in role.get('owned_processes',[]):
  ctypes.set_last_error(0);h=k.OpenProcess(0x1000,False,p['pid']);err=ctypes.get_last_error();code=wintypes.DWORD()
  if not h:
   state='NOT_PRESENT' if err==87 else 'UNKNOWN'
   row={**p,'role':role['role'],'state':state,'win_error':err}
  else:
   observed=process_time(p['pid']);ok=k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h)
   state='PID_REUSED_NOT_OWNED' if observed!=p['creation_time_100ns'] else ('EXITED' if ok and code.value!=259 else 'ACTIVE_OR_UNKNOWN')
   row={**p,'role':role['role'],'observed_creation':observed,'exit_code':code.value if ok else None,'state':state}
  rows.append(row)
assert all(x['state'] in ('NOT_PRESENT','PID_REUSED_NOT_OWNED','EXITED') for x in rows),rows
at=datetime.now(timezone.utc).isoformat()
O=M/'ops_final_006';O.mkdir(exist_ok=False)
for name in ('AUTHOR_READONLY_STATUS.json','QUOTA_READONLY.json','OLD_GOAL_READONLY.json','PROCESS_START.json','PROCESS_EXIT.json'):
 (O/name).write_bytes((probe/name).read_bytes())
evidence={'at':at,'generator':'COORDINATOR_NONMODEL_COMPLETION_ATTESTATION','activation_id':K['run_id'],'reason':'SAFE_CLOSEOUT_AT_CONCRETE_METHOD_BOUNDARY_WITH_REVIEW_RESERVE','native_author_last_turn':author['last_turns'][-1],'all_registered_native_roles_terminal':True,'native_verifications_inflight':0,'owned_process_liveness':rows,'old_goal':old,'last_actual_quota':quota,'quota_threshold_reached':False,'hard_end_reached':False,'T0':K['T0_utc'],'hard_end':K['hard_end_utc'],'provider_cancellation':'NOT_REQUESTED; actual completed responses retained; backend internals UNKNOWN','prior_control_error':'late steer to already completed turn; preserved CONTROLLER_ERROR at09:41:51; owned appserver exited0; no author restart','old_goal_mutated':False,'new_goal_created':False,'no_next_round':True,'outer_coordinator':'publication-only closeout remains; no further mathematical task or native model dispatch'}
raw=(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n').encode()
target=R/'controller_recovery_004/STOP_EVIDENCE.json';assert not target.exists();target.write_bytes(raw)
(O/'STOP_EVIDENCE.json').write_bytes(raw)
(O/'ROLE_REGISTRY_FINAL.json').write_bytes((R/'ROLE_REGISTRY.json').read_bytes())
(O/'finalize_runtime_evidence_006.py').write_bytes(Path(__file__).read_bytes())
close={'at':at,'activation_id':K['run_id'],'reason':'all native author/verifier roles completed; exact local process liveness checked; no more model dispatch; manual final archive in progress','evidence_sha256':hashlib.sha256(raw).hexdigest()}
gate=R/'WATCHDOG_CLOSE.json';assert not gate.exists();gate.write_text(json.dumps(close,indent=2)+'\n',encoding='utf8')
(O/'WATCHDOG_CLOSE.json').write_bytes(gate.read_bytes())
print(json.dumps({'native_roles_terminal':True,'owned_live_model_processes':0,'old_goal_status':old['status'],'remaining_percent':quota['remaining_percent'],'watchdog_close_requested':True,'evidence_sha256':hashlib.sha256(raw).hexdigest()}))

