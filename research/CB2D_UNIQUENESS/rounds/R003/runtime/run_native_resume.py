"""Resume the real existing native main once; maintain the R003 deadline."""
import hashlib,json,os,subprocess,sys,time,urllib.request
from datetime import datetime,timezone
from pathlib import Path

R=Path(__file__).resolve().parent
G=R/'native/generation'
V=R/'native/verification'
ROUND=R.parent
RUN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
EXE=Path(r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe')
PY=Path(r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe')
VP=Path(r'C:\Users\dell\src\Rethlas\agents\verification\.venv-win\Scripts\python.exe')
SESSION=Path(r'C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T11-01-49-01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.jsonl')
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
def now(): return datetime.now(timezone.utc).isoformat()
def write(name,obj): (R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if (R/'ACTIVATION_BINDING.json').exists() or (R/'NATIVE_MAIN_PROCESS.json').exists():
    raise SystemExit('R003 already dispatched: inspect/reuse the existing activation, never duplicate or reset it.')
assert time.time()<clock['HARD_END_unix']
assert SESSION.is_file()
existing=subprocess.run(['powershell','-NoProfile','-Command',"Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'codex.exe' -and $_.CommandLine -like '*"+RUN+"*' } | Select-Object ProcessId,Name | ConvertTo-Json -Compress"],capture_output=True)
write('PRE_RESUME_PROCESS_CHECK.json',{'at_utc':now(),'returncode':existing.returncode,'stdout':existing.stdout.decode(errors='replace'),'stderr':existing.stderr.decode(errors='replace')})
if existing.returncode or existing.stdout.strip(): raise SystemExit('Potential same-main process conflict; inspect before any launch.')
try:
    urllib.request.urlopen('http://127.0.0.1:8193/health',timeout=2)
    raise SystemExit('8193 is occupied. Do not reuse/restart an unknown service.')
except OSError: pass
env=os.environ.copy()
env.update({'PYTHONIOENCODING':'utf-8','VERIFY_PROOF_URL':'http://127.0.0.1:8193/verify','CODEX_BIN':str(EXE),'CODEX_MODEL':'gpt-6-astra','CODEX_REASONING_EFFORT':'ultra','CODEX_TIMEOUT_SECONDS':str(max(1,int(clock['HARD_END_unix']-time.time())))})
vlog=(R/'VERIFIER_SERVER.log').open('wb')
ver=subprocess.Popen([str(VP),'-m','uvicorn','api.server:app','--host','127.0.0.1','--port','8193'],cwd=V,env=env,stdout=vlog,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
write('VERIFIER_PROCESS.json',{'pid':ver.pid,'created_at_utc':now(),'cwd':str(V),'endpoint':'http://127.0.0.1:8193','owned_by_round':'CB2D-R003-20261016'})
proc=None
stop=[]
timed_out=False
error=None
binding=None
try:
    health=None
    for _ in range(30):
        if ver.poll() is not None: raise RuntimeError('Dedicated native verifier startup failed.')
        try:
            with urllib.request.urlopen('http://127.0.0.1:8193/health',timeout=2) as response: health=json.load(response)
            break
        except OSError: time.sleep(1)
    if not health: raise RuntimeError('Dedicated verifier not healthy.')
    write('VERIFIER_HEALTH.json',health)
    assert health.get('model')=='gpt-6-astra' and health.get('reasoning_effort')=='ultra'
    doctor_cmd=['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(R/'scoped_horizon_doctor.ps1'),'doctor']
    write('HORIZON_DOCTOR_REQUEST.json',{'saved_before_call_at_utc':now(),'argv':doctor_cmd,'adapter_scope':'Exact installed native launcher copy with only 8092 replaced by owned 8193; original launcher/workspace/shared service unchanged.','native_model_task_launched':False})
    doctor=subprocess.run(doctor_cmd,capture_output=True,timeout=120)
    (R/'HORIZON_DOCTOR.txt').write_bytes(doctor.stdout+doctor.stderr)
    write('HORIZON_DOCTOR_RECEIPT.json',{'observed_at_utc':now(),'exit_code':doctor.returncode,'action':'doctor','formalization_launched':False,'output_sha256':hashlib.sha256(doctor.stdout+doctor.stderr).hexdigest(),'output_file':'HORIZON_DOCTOR.txt','shared_service_mutations':[]})
    if doctor.returncode:raise RuntimeError('Scoped native Horizon doctor failed; inspect preserved output.')
    cmd=[str(EXE),'exec','--ignore-user-config','--dangerously-bypass-approvals-and-sandbox','--skip-git-repo-check','--json','-C',str(G),'-m','gpt-6-astra','-c','model_reasoning_effort="ultra"','-c','features.multi_agent=true','-c','agents.max_threads=4','-c','agents.max_depth=1','-c','agents.default_subagent_model="gpt-6-astra"','-c','agents.default_subagent_reasoning_effort="ultra"','-c','mcp_servers.reasoning_agent.command='+json.dumps(str(PY).replace('\\','/')),'-c','mcp_servers.reasoning_agent.args=['+json.dumps(str(G/'mcp/server.py').replace('\\','/'))+']','-c','mcp_servers.reasoning_agent.tool_timeout_sec=3600','-o',str(R/'NATIVE_MAIN_FINAL.md'),'resume',RUN,'-']
    prompt=(ROUND/'input/dispatch_000.md').read_bytes()
    ledger=json.loads((R/'DISPATCH_LEDGER.jsonl').read_text(encoding='utf-8').splitlines()[0])
    assert hashlib.sha256(prompt).hexdigest()==ledger['sha256']
    session_offset=SESSION.stat().st_size
    write('NATIVE_MAIN_DISPATCH.json',{'started_at_utc':now(),'command':cmd,'mechanism':'native codex exec resume exact existing RUN_ID','prompt_file':'input/dispatch_000.md','prompt_sha256':hashlib.sha256(prompt).hexdigest(),'pre_resume_session_offset':session_offset,'model':'gpt-6-astra','reasoning_effort':'ultra','max_active_roles':4,'environment_overrides':{k:env[k] for k in ['VERIFY_PROOF_URL','CODEX_MODEL','CODEX_REASONING_EFFORT','CODEX_TIMEOUT_SECONDS']}})
    out=(R/'NATIVE_MAIN.events.jsonl').open('wb')
    err=(R/'NATIVE_MAIN.stderr.log').open('wb')
    proc=subprocess.Popen(cmd,cwd=G,env=env,stdin=subprocess.PIPE,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
    write('NATIVE_MAIN_PROCESS.json',{'pid':proc.pid,'started_at_utc':now(),'cwd':str(G),'owned_verifier_pid':ver.pid,'RUN_ID':RUN,'command':cmd})
    proc.stdin.write(prompt);proc.stdin.close()
    stream_offset=0
    while proc.poll() is None and time.time()<clock['HARD_END_unix']:
        with (R/'NATIVE_MAIN.events.jsonl').open('rb') as stream:
            stream.seek(stream_offset)
            for raw in stream:
                try: event=json.loads(raw)
                except ValueError: continue
                if event.get('type')=='thread.started':
                    if event.get('thread_id')!=RUN: raise RuntimeError('Resume returned a different native identity; stop instead of accepting a substitute.')
                    if binding is None:
                        binding={'round':'CB2D-R003-20261016','fixed_input_commit':'a418c46e7c75d61aa1e85224d27e6dea8e570128','mathematical_baseline':'8f32bc33759f9a789e597ddb8c09102970ae1e89','RUN_ID':RUN,'ACTIVATION_ID':'PENDING_ACTUAL_RESUMED_TURN_CONTEXT','native_problem_id':'cb2d/CB2D-R001-20261016','goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_unix':clock['T0_unix'],'HARD_END_unix':clock['HARD_END_unix'],'native_resume_return':event,'workspace':str(G),'publication_branch':'root/cb2d-r003-20261016','bound_at_utc':now()}
                        write('ACTIVATION_BINDING.json',binding)
            stream_offset=stream.tell()
        if binding and binding['ACTIVATION_ID'].startswith('PENDING'):
            with SESSION.open('rb') as sf:
                sf.seek(session_offset)
                for raw in sf:
                    try: event=json.loads(raw)
                    except ValueError: continue
                    if event.get('type')=='turn_context':
                        payload=event.get('payload',{})
                        if payload.get('turn_id'):
                            actual={'timestamp':event.get('timestamp'),'turn_id':payload.get('turn_id'),'cwd':payload.get('cwd'),'model':payload.get('model'),'effort':payload.get('effort')}
                            binding['ACTIVATION_ID']=payload['turn_id'];binding['actual_resumed_turn_context']=actual
                            binding['input_manifest_sha256']=json.loads((R/'INPUT_VERIFICATION.json').read_text(encoding='utf-8'))['manifest_sha256']
                            write('ACTIVATION_BINDING.json',binding)
                            write('NATIVE_MODEL_RECEIPTS.json',{'source':'actual new turn_context appended by native resumed CLI','receipt':actual,'server_weights_attestation':'NOT_AVAILABLE'})
                            (G/'runtime/ACTIVATION_BINDING.json').write_bytes((R/'ACTIVATION_BINDING.json').read_bytes())
                            if payload.get('model')!='gpt-6-astra' or payload.get('effort')!='ultra': raise RuntimeError('Actual native model configuration mismatch.')
                            break
        time.sleep(2)
    timed_out=proc.poll() is None
except BaseException as exc:
    error=repr(exc)
finally:
    for kind,owned in [('owned_native_main_tree',proc),('owned_verifier_tree',ver)]:
        if owned is not None and owned.poll() is None:
            result=subprocess.run(['taskkill','/PID',str(owned.pid),'/T','/F'],capture_output=True)
            stop.append({'kind':kind,'pid':owned.pid,'returncode':result.returncode,'stdout':result.stdout.decode(errors='replace'),'stderr':result.stderr.decode(errors='replace')})
            try: owned.wait(timeout=20)
            except subprocess.TimeoutExpired: pass
    write('NATIVE_PROCESS_STOP.json',{'at_utc':now(),'hard_timeout':timed_out,'native_exit_code':proc.returncode if proc else None,'RUN_ID':RUN,'error':error,'stop_receipts':stop,'provider_cancellation':'UNKNOWN_WHERE_NO_PROVIDER_RECEIPT','other_project_process_actions':[]})
    print(json.dumps({'native_exit':proc.returncode if proc else None,'hard_timeout':timed_out,'error':error,'bound':binding is not None}))
