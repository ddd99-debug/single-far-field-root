from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1];R=A/'runtime';M=A/'native/generation/results/c143'
s=(R/'native_controller_003.py').read_text(encoding='utf8')
s=s.replace('controller_recovery_003','controller_recovery_004').replace('ops_recovery_003','ops_recovery_004').replace('ACTUAL_RECOVERY_PROMPT_003.txt','ACTUAL_RECOVERY_PROMPT_004.txt').replace('owned_author_app_server_recovery_003','owned_author_app_server_recovery_004')
s=s.replace("and role['state']=='stopped'","and role['state'] in ('stopped','UNKNOWN')")
s=s.replace("assert all(process_time(x['pid'])!=x['creation_time_100ns'] for x in role['owned_processes'])","assert all(not owned_live(x) for x in role['owned_processes'])")
extra="""def owned_live(proc):
 current=process_time(proc['pid'])
 if current is None or current!=proc['creation_time_100ns']:return False
 import ctypes
 from ctypes import wintypes
 k=ctypes.WinDLL('kernel32',use_last_error=True)
 k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
 k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
 h=k.OpenProcess(0x1000,False,proc['pid']);assert h,'Unable to query owned process liveness'
 try:
  code=wintypes.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(code)),'Owned process exit status UNKNOWN'
  log('OWNED_LIVENESS.jsonl',{'at':now(),'pid':proc['pid'],'creation':current,'exit_code':code.value,'still_active':code.value==259})
  return code.value==259
 finally:k.CloseHandle(h)
"""
s=s.replace("def start(promptfile):",extra+"\ndef start(promptfile):")
out=R/'native_controller_004.py';assert not out.exists() and not (R/'controller_recovery_004').exists()
compile(s,str(out),'exec');out.write_text(s,encoding='utf8')
P=M/'ops_recovery_004';P.mkdir();shutil.copyfile(out,P/out.name)
prompt=(A/'ACTUAL_RECOVERY_PROMPT_003.txt').read_text(encoding='utf8')+"""
Additional exact operations note: recovery attempt003 did not dispatch a model. Its preflight incorrectly treated an exited Windows process object as still running because GetProcessTimes retains its creation timestamp while another handle exists. Read-only GetExitCodeProcess confirms old author appserver40688 exit_code0, not STILL_ACTIVE; original22480 no longer exists. A fresh thread/read confirms the latest original-author turn is interrupted, not completed. The corrected same-thread recovery checks both creation identity and actual exit status; it does not remove ownership or concurrency protection. Preserve this failed preflight, do not describe it as an author/reviewer mathematical failure. The original activation remains ongoing and its clock unchanged.
"""
(A/'ACTUAL_RECOVERY_PROMPT_004.txt').write_text(prompt,encoding='utf8');(P/'ACTUAL_RECOVERY_PROMPT_004.md').write_text(prompt,encoding='utf8')
decision={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C143_20261016T022404Z','action':'same author interrupted turn recovery, original clock','failed_attempt003_model_requests':0,'failed_preflight_cause':'terminated Windows process object retained creation time; exit status0 independently confirmed','changed_check':'check creation AND GetExitCodeProcess rather than creation alone','native_last_turn_status':'interrupted','old_goal_status':'paused','quota_remaining':22,'same_original_epoch':1792660291,'code_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
(P/'RECOVERY_DECISION.json').write_text(json.dumps(decision,indent=2)+'\n',encoding='utf8')
print(json.dumps(decision))

