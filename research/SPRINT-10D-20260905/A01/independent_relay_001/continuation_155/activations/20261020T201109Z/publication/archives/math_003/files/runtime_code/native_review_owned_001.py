"""Call the installed Rethlas native verifier implementation in an owned, bounded process.

No service or shared configuration changes. The invocation-local bridge removes the native builder bypass flag and adds no permission override. The upstream build_prompt,
build_codex_command, run_codex_verification and AGENTS.md are used unchanged.
The local Windows job makes this activation's verifier process tree stoppable
without interrupting the shared HTTP service or unrelated projects.
"""
from pathlib import Path
from datetime import datetime,timezone
import ctypes,hashlib,json,os,sys
from ctypes import wintypes

A=Path(__file__).resolve().parents[1];K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
packet=Path(sys.argv[1]).resolve()
request_path=packet/'NATIVE_REQUEST.json'
assert request_path.is_file(),'Actual native statement/proof wire request must be frozen before dispatch'
request=json.loads(request_path.read_bytes())
V=A/'native/verification'
now=lambda:datetime.now(timezone.utc).isoformat();sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
assert packet.is_relative_to(A/'native/generation/results/c155')
frozen=json.loads((packet/'FROZEN_MANIFEST.json').read_bytes())
for row in frozen['files']:
 source=packet/row['path'];raw=source.read_bytes()
 assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],'Frozen review bytes changed'
assert request['statement']==(packet/'STATEMENT.md').read_text(encoding='utf8')
assert request['proof']==(packet/'PROOF.md').read_text(encoding='utf8')
assert datetime.now(timezone.utc)<datetime.fromisoformat(K['fresh_latest_start_utc'])
assert not (A/'runtime/STOP_NOW.json').exists() and not (A/'runtime/STOP_LONG_DISPATCH.json').exists()
assert not (packet/'NATIVE_CALL_STARTED.json').exists(),'No duplicate native verifier'
gate=json.loads((A/'runtime/verifier_gate/FINAL_BUILDER_CAPABILITY_GATE.json').read_bytes())
assert gate['model_requests_in_probe']==0
assert gate['features']=={'multi_agent':False,'multi_agent_v2':False} and gate['agents_enabled'] is False
assert gate['effort']=='ultra' and gate['service_tier']=='priority'
exact=json.loads((A/'runtime/verifier_gate/REVIEW_CAPABILITY_BINDING.json').read_bytes())
wrapper=A/'runtime/verifier_gate/codex_controlled.cmd'
for name,value in exact['local_files'].items():
 assert sha((A/'runtime/verifier_gate'/name).read_bytes())==value,'Exact final builder capability input changed'
assert sha(Path(gate['final_native_argv'][0]).read_bytes())==gate['binary_sha256']
binding=json.loads((A/'runtime/verifier_gate/NATIVE_IMPLEMENTATION_BINDING.json').read_bytes())
for row in binding['files']:
 assert sha((V/row['path']).read_bytes())==row['sha256'],'Native implementation copy changed'
assert not any(r.get('state')=='active' for r in json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())['roles']),'Author must be terminal before review'
assert set(request)=={'statement','proof'},'Native interface consumes exactly statement and proof'
os.environ['CODEX_BIN']=str(wrapper)
os.environ['CODEX_MODEL']='gpt-6-astra'
os.environ['CODEX_REASONING_EFFORT']='ultra'
os.environ['CODEX_TIMEOUT_SECONDS']='3600'
sys.path.insert(0,str(V));from api import server as native
assert native.CODEX_MODEL=='gpt-6-astra' and native.CODEX_REASONING_EFFORT=='ultra'
assert native.CODEX_TIMEOUT_SECONDS==3600  # existing supported invocation-local environment setting

class Basic(ctypes.Structure):
 _fields_=[('PerProcessUserTimeLimit',ctypes.c_int64),('PerJobUserTimeLimit',ctypes.c_int64),('LimitFlags',wintypes.DWORD),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),('ActiveProcessLimit',wintypes.DWORD),('Affinity',ctypes.c_size_t),('PriorityClass',wintypes.DWORD),('SchedulingClass',wintypes.DWORD)]
class IO(ctypes.Structure):
 _fields_=[(n,ctypes.c_uint64) for n in ['ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount']]
class Extended(ctypes.Structure):
 _fields_=[('BasicLimitInformation',Basic),('IoInfo',IO),('ProcessMemoryLimit',ctypes.c_size_t),('JobMemoryLimit',ctypes.c_size_t),('PeakProcessMemoryUsed',ctypes.c_size_t),('PeakJobMemoryUsed',ctypes.c_size_t)]
kernel=ctypes.WinDLL('kernel32',use_last_error=True)
kernel.CreateJobObjectW.argtypes=[ctypes.c_void_p,wintypes.LPCWSTR];kernel.CreateJobObjectW.restype=wintypes.HANDLE
kernel.SetInformationJobObject.argtypes=[wintypes.HANDLE,ctypes.c_int,ctypes.c_void_p,wintypes.DWORD]
kernel.AssignProcessToJobObject.argtypes=[wintypes.HANDLE,wintypes.HANDLE]
kernel.GetCurrentProcess.restype=wintypes.HANDLE;kernel.CloseHandle.argtypes=[wintypes.HANDLE]
job=kernel.CreateJobObjectW(None,None);assert job,'Cannot create bounded native job; no verifier started'
limits=Extended();limits.BasicLimitInformation.LimitFlags=0x2000
assert kernel.SetInformationJobObject(job,9,ctypes.byref(limits),ctypes.sizeof(limits)),'Cannot set job containment; no verifier started'
assert kernel.AssignProcessToJobObject(job,kernel.GetCurrentProcess()),'Cannot bind own verifier job; no verifier started'
from hard_stop_watchdog import process_time
ready=json.loads((A/'runtime/watchdog/READY.json').read_bytes());assert process_time(ready['pid'])==ready['creation_time_100ns']
registry_path=A/'runtime/ROLE_REGISTRY.json';reg=json.loads(registry_path.read_bytes());assert reg['native_verifications_inflight']==0
assert len([r for r in reg['roles'] if r['state']=='active'])<2
rid=native._allocate_run_id(request['statement'])
role={'role':'verifier_'+packet.name,'state':'active','native_run_id':rid,'owned_processes':[{'pid':os.getpid(),'creation_time_100ns':process_time(os.getpid()),'kind':'owned_verifier_wrapper_with_kill_on_close_job'}]}
reg['roles'].append(role);reg['native_verifications_inflight']=1;save(registry_path,reg)
meta={'at':now(),'native_run_id':rid,'native_workspace':str(V),'native_implementation':str(V/'api/server.py'),'installed_source':'C:/Users/dell/src/Rethlas/agents/verification/api/server.py','byte_identical_local_copy':True,'capability_gate':'runtime/verifier_gate/FINAL_BUILDER_CAPABILITY_GATE.json','recursive_delegation_disabled_per_invocation':True,'actual_role_upper_bound_in_this_stage':2,'implementation_sha256':sha((V/'api/server.py').read_bytes()),'channel':'installed native verification implementation, owned process invocation; not an HTTP response','requested_model':native.CODEX_MODEL,'requested_effort':native.CODEX_REASONING_EFFORT,'codex_bin':native.CODEX_BIN,'timeout_seconds':3600,'job_containment_active':True,'job_containment_is_not_role_cap':True,'wrapper_pid':os.getpid(),'hard_end_utc':K['hard_end_utc'],'shared_service_modified':False,'backend_attestation':'UNKNOWN','request_file':request_path.name,'request_sha256':sha(request_path.read_bytes()),'author_request_sha256':sha((packet/'REQUEST.json').read_bytes())}
save(packet/'NATIVE_CALL_STARTED.json',meta);print(json.dumps(meta),flush=True)
try:
 result=native.run_codex_verification(rid,request['statement'],request['proof'])
 save(packet/'ACTUAL_RESPONSE.json',result)
 original=native._verification_path(rid);raw=original.read_bytes();assert json.loads(raw)==result
 (packet/'NATIVE_VERIFICATION.json').write_bytes(raw)
 save(packet/'NATIVE_RETURN_BINDING.json',{'at':now(),'native_run_id':rid,'native_verification_sha256':sha(raw),'request_sha256':meta['request_sha256'],'verdict':result.get('verdict'),'actual_native_return':True,'HTTP_used':False,'semantic_match':True})
 print(json.dumps({'native_actual_return':True,'verdict':result.get('verdict'),'native_run_id':rid}),flush=True)
except Exception as e:
 save(packet/'NATIVE_TOOL_ERROR.json',{'at':now(),'error_type':type(e).__name__,'error':str(e),'native_run_id':rid,'mathematical_verdict':'NONE_FROM_TOOL_ERROR','automatic_retry':False})
 raise
finally:
 reg=json.loads(registry_path.read_bytes())
 for r in reg['roles']:
  if r.get('native_run_id')==rid:r['state']='completed' if (packet/'ACTUAL_RESPONSE.json').exists() else 'stopped'
 reg['native_verifications_inflight']=0;save(registry_path,reg)
 save(packet/'OWNED_PROCESS_FINISHED.json',{'at':now(),'pid':os.getpid(),'native_run_id':rid,'child_scope':'this native call only','job_handle_closed_on_process_exit':True})
 # The non-inheritable job handle closes on process exit. Closing it explicitly
 # while this process is still in the job would terminate the wrapper early.
