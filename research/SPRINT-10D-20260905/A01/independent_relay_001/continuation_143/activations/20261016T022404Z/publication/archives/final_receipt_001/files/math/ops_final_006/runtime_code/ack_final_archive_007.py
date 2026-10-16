from pathlib import Path
from datetime import datetime,timezone
import ctypes,json,hashlib,time
from ctypes import wintypes
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1];P=A/'publication';R=A/'runtime';M=A/'native/generation/results/c143';O=M/'ops_final_006'
last=json.loads((P/'LAST_PUBLICATION.json').read_bytes());rr=Path(last['readback_file']);r=json.loads(rr.read_bytes())
assert 'final_002' in str(rr) and r['remote_all_bytes_equal'] and r['local_head_index_branch_policy_preserved'] and r['PR91_preserved'] and r['C064_absent']
assert all(x['state'] in ('completed','stopped','not_started') for x in json.loads((R/'ROLE_REGISTRY.json').read_bytes())['roles'])
gate=P/'FINAL_ARCHIVE_DONE.json';assert not gate.exists()
v={'at':datetime.now(timezone.utc).isoformat(),'generator':'NONMODEL','head':last['head'],'readback_file':str(rr),'readback_sha256':hashlib.sha256(rr.read_bytes()).hexdigest(),'model_calls':0,'native_model_roles':'all completed; see exact STOP_EVIDENCE','mathematical_status':'T_Q1 and general CB UNRESOLVED; not reassessed by archiver','next_activation_started':False}
gate.write_text(json.dumps(v,indent=2)+'\n',encoding='utf8');(O/gate.name).write_bytes(gate.read_bytes())
end=time.monotonic()+20
while not (R/'deadline_archive/CLOSED.json').exists() and time.monotonic()<end:time.sleep(.5)
assert (R/'deadline_archive/CLOSED.json').exists(),'Closure request saved; no false closure claim'
(O/'DEADLINE_ARCHIVER_CLOSED.json').write_bytes((R/'deadline_archive/CLOSED.json').read_bytes())
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
rows=[]
for directory in ('watchdog','resource_guard_005','deadline_archive'):
 ready=json.loads((R/directory/'READY.json').read_bytes());pid=ready['pid'];expect=ready['creation_time_100ns']
 ctypes.set_last_error(0);h=k.OpenProcess(0x1000,False,pid);err=ctypes.get_last_error();code=wintypes.DWORD()
 if h:
  observed=process_time(pid);ok=k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h)
  state='PID_REUSED_NOT_OWNED' if observed!=expect else ('EXITED' if ok and code.value!=259 else 'ACTIVE_OR_UNKNOWN')
  row={'role':directory,'pid':pid,'expected_creation':expect,'observed_creation':observed,'exit_code':code.value if ok else None,'state':state}
 else:row={'role':directory,'pid':pid,'expected_creation':expect,'state':'NOT_PRESENT' if err==87 else 'UNKNOWN','win_error':err}
 rows.append(row)
at=datetime.now(timezone.utc).isoformat()
(O/'NONMODEL_TERMINAL_LIVENESS.json').write_text(json.dumps({'at':at,'rows':rows,'no_termination_called':True},indent=2)+'\n',encoding='utf8')
(M/'PUBLICATION_COMPLETION.md').write_text('# Final mathematical archive read back\n\nThe final mathematical archive commit is '+last['head']+'. Every newly added path was read back from that exact commit and its bytes, SHA256 and Git blob hash matched. Existing reused objects retain their own immutable links. The saved readback is published in the subsequent receipt snapshot; it cannot include its own hash recursively.\n\nNative research and verification are complete. The old Goal remains actually observed paused. The deadline archiver acknowledged the final-archive gate and its actual local process state is separately recorded. No new model request, Goal, Pharos run, timer or C144 was started. T_Q1 and general CB remain UNRESOLVED.\n',encoding='utf8')
(M/'RESUME_PUBLICATION_ADDENDUM.md').write_text('# Final recovery addendum\n\nThe publication step described as pending in FINAL_RESUME is now complete at fixed commit '+last['head']+'. Read PUBLICATION_COMPLETION and ops_final_006/FINAL_ARCHIVE_DONE.json. A following receipt commit adds the exact remote readback and archival helper terminal records only; it does not alter the mathematics or resume research.\n',encoding='utf8')
print(json.dumps({'fixed_final_math_commit':last['head'],'readback_all_bytes_equal':True,'deadline_archiver_closed':True,'nonmodel_helper_states':rows}))

