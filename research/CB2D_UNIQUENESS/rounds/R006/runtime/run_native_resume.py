"""Resume the exact existing native main once, with workspace-write sandbox."""
import hashlib,json,os,socket,subprocess,time,urllib.request
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;A=R;G=R/'native/generation';V=R/'native/verification';ROUND=R.parent
RUN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
EXE=Path(r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe')
PY=Path(r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe')
VP=Path(r'C:\Users\dell\src\Rethlas\agents\verification\.venv-win\Scripts\python.exe')
SESSION=Path(r'C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T11-01-49-01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.jsonl')
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
def now():return datetime.now(timezone.utc).isoformat()
def write(name,obj):(A/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def stop_owned(kind,p):
    if p is None or p.poll() is not None:return None
    r=subprocess.run(['taskkill','/PID',str(p.pid),'/T','/F'],capture_output=True)
    try:p.wait(timeout=15)
    except subprocess.TimeoutExpired:pass
    return {'kind':kind,'pid':p.pid,'returncode':r.returncode,'stdout':r.stdout.decode(errors='replace'),'stderr':r.stderr.decode(errors='replace')}
if (A/'ACTIVATION_BINDING.json').exists() or (A/'NATIVE_MAIN_PROCESS.json').exists():raise SystemExit('Continuation already dispatched; no duplicate.')
assert time.time()<clock['HARD_END_unix'] and SESSION.is_file()
existing=subprocess.run(['powershell','-NoProfile','-Command',"Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'codex.exe' -and $_.CommandLine -like '*"+RUN+"*' } | Select-Object ProcessId,Name | ConvertTo-Json -Compress"],capture_output=True)
write('PRE_RESUME_PROCESS_CHECK.json',{'at_utc':now(),'returncode':existing.returncode,'stdout':existing.stdout.decode(errors='replace'),'stderr':existing.stderr.decode(errors='replace')})
if existing.returncode or existing.stdout.strip():raise SystemExit('Potential same-main conflict; no launch.')
with socket.socket() as s:
    if s.connect_ex(('127.0.0.1',8193))==0:raise SystemExit('Port 8193 occupied; leave other service unchanged.')
env=os.environ.copy();env.update({'PYTHONIOENCODING':'utf-8','VERIFY_PROOF_URL':'http://127.0.0.1:8193/verify','CODEX_BIN':str(EXE),'CODEX_MODEL':'gpt-6-astra','CODEX_REASONING_EFFORT':'ultra','CODEX_TIMEOUT_SECONDS':str(max(1,int(clock['HARD_END_unix']-time.time())))})
vlog=(A/'VERIFIER_SERVER.log').open('wb')
ver=subprocess.Popen([str(VP),'-m','uvicorn','api.server:app','--host','127.0.0.1','--port','8193'],cwd=V,env=env,stdout=vlog,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
write('VERIFIER_PROCESS.json',{'pid':ver.pid,'created_at_utc':now(),'cwd':str(V),'endpoint':'http://127.0.0.1:8193','owned_by_round':'CB2D-R006','verification_submission_policy':'No actual model verification until complete blueprint and permitted runner policy confirmed.'})
proc=None;doctor=None;stop=[];timed_out=False;error=None;binding=None;session_offset=0;stream_offset=0
try:
    health=None
    for _ in range(30):
        if ver.poll() is not None:raise RuntimeError('Round-owned verifier startup failed.')
        try:
            with urllib.request.urlopen('http://127.0.0.1:8193/health',timeout=2) as response:health=json.load(response)
            break
        except OSError:time.sleep(1)
    if not health:raise RuntimeError('Round-owned verifier health unavailable.')
    write('VERIFIER_HEALTH.json',health)
    assert health.get('model')=='gpt-6-astra' and health.get('reasoning_effort')=='ultra'
    doctor_cmd=['powershell','-NoProfile','-File',str(R/'scoped_horizon_doctor.ps1'),'-Action','doctor']
    write('HORIZON_DOCTOR_REQUEST.json',{'saved_before_dispatch_at_utc':now(),'argv':doctor_cmd,'scope':'Read-only doctor, isolated verifier endpoint; no execution-policy override, no task/run launch.'})
    try:
        dr=subprocess.run(doctor_cmd,capture_output=True,timeout=60)
        write('HORIZON_DOCTOR_RECEIPT.json',{'observed_at_utc':now(),'argv':doctor_cmd,'returncode':dr.returncode,'stdout':dr.stdout.decode('utf-8',errors='replace'),'stderr':dr.stderr.decode('utf-8',errors='replace'),'mutations_requested':[]})
    except subprocess.TimeoutExpired as de:
        write('HORIZON_DOCTOR_RECEIPT.json',{'observed_at_utc':now(),'argv':doctor_cmd,'timeout_seconds':60,'stdout':(de.stdout or b'').decode('utf-8',errors='replace'),'stderr':(de.stderr or b'').decode('utf-8',errors='replace'),'mutations_requested':[]})
    cmd=[str(EXE),'exec','--ignore-user-config','--skip-git-repo-check','--json','-C',str(G),'-m','gpt-6-astra','-c','model_reasoning_effort="ultra"','-c','approval_policy="on-request"','-c','approvals_reviewer="auto_review"','-c','default_permissions=":workspace"','-c','windows.sandbox="unelevated"','-c','features.multi_agent=true','-c','agents.max_threads=4','-c','agents.max_depth=1','-c','agents.default_subagent_model="gpt-6-astra"','-c','agents.default_subagent_reasoning_effort="ultra"','-c','mcp_servers.reasoning_agent.command='+json.dumps(str(PY).replace('\\','/')),'-c','mcp_servers.reasoning_agent.args=['+json.dumps(str(G/'mcp/server.py').replace('\\','/'))+']','-c','mcp_servers.reasoning_agent.cwd='+json.dumps(str(G).replace('\\','/')),'-c','mcp_servers.reasoning_agent.tool_timeout_sec=3600','-o',str(A/'NATIVE_MAIN_FINAL.md'),'resume',RUN,'-']
    assert not any('bypass' in x for x in cmd)
    prompt=(ROUND/'input/dispatch_000.md').read_bytes();ledger=json.loads((A/'DISPATCH_LEDGER.jsonl').read_text(encoding='utf-8').splitlines()[0])
    assert hashlib.sha256(prompt).hexdigest()==ledger['sha256']
    session_offset=SESSION.stat().st_size
    write('NATIVE_MAIN_DISPATCH.json',{'started_at_utc':now(),'command':cmd,'mechanism':'native codex exec resume exact existing RUN_ID','prompt_file':'input/dispatch_000.md','prompt_sha256':hashlib.sha256(prompt).hexdigest(),'pre_resume_session_offset':session_offset,'model':'gpt-6-astra','reasoning_effort':'ultra','max_active_roles':4,'requested_sandbox':'workspace-write','environment_overrides':{k:env[k] for k in ['VERIFY_PROOF_URL','CODEX_MODEL','CODEX_REASONING_EFFORT','CODEX_TIMEOUT_SECONDS']}})
    out=(A/'NATIVE_MAIN.events.jsonl').open('wb');err=(A/'NATIVE_MAIN.stderr.log').open('wb')
    proc=subprocess.Popen(cmd,cwd=G,env=env,stdin=subprocess.PIPE,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
    write('NATIVE_MAIN_PROCESS.json',{'pid':proc.pid,'started_at_utc':now(),'cwd':str(G),'owned_verifier_pid':ver.pid,'RUN_ID':RUN,'command':cmd})
    proc.stdin.write(prompt);proc.stdin.close()
    while True:
        with (A/'NATIVE_MAIN.events.jsonl').open('rb') as stream:
            stream.seek(stream_offset)
            while True:
                pos=stream.tell();line=stream.readline()
                if not line or not line.endswith(b'\n'):stream.seek(pos);break
                try:event=json.loads(line)
                except ValueError:continue
                if event.get('type')=='thread.started':
                    if event.get('thread_id')!=RUN:raise RuntimeError('Different native identity returned; reject substitute.')
                    if binding is None:
                        binding={'round':'CB2D-R006','fixed_task_commit':'c1a8552dfc72addae57bdc91335dfcf1fbbaa20c','mathematical_baseline':'f5b186aa48bf1b36d50439b5116a1755068e265f','RUN_ID':RUN,'ACTIVATION_ID':'PENDING_ACTUAL_RESUMED_TURN_CONTEXT','native_problem_id':'cb2d/CB2D-R001-20261016','goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_unix':clock['T0_unix'],'HARD_END_unix':clock['HARD_END_unix'],'native_resume_return':event,'workspace':str(G),'publication_branch':'root/cb2d-r006-20261017','bound_at_utc':now()}
                        write('ACTIVATION_BINDING.json',binding)
            stream_offset=stream.tell()
        if binding and binding['ACTIVATION_ID'].startswith('PENDING'):
            with SESSION.open('rb') as sf:
                sf.seek(session_offset)
                for line in sf:
                    try:event=json.loads(line)
                    except ValueError:continue
                    if event.get('type')!='turn_context':continue
                    p=event.get('payload',{})
                    if not p.get('turn_id'):continue
                    actual={k:p.get(k) for k in ['turn_id','cwd','model','effort','approval_policy','approvals_reviewer','sandbox_policy','permission_profile','workspace_roots']};actual['timestamp']=event.get('timestamp')
                    binding['ACTIVATION_ID']=p['turn_id'];binding['EXECUTION_TURN_ID']=p['turn_id'];binding['actual_resumed_turn_context']=actual;binding['continuation_of_round']='R005';binding['sealed_baseline']='54f7103bc5fbc3c21ac86265a8fd97f708f2b705';binding['T0_reset']=False
                    binding['input_manifest_sha256']=hashlib.sha256((ROUND/'MANIFEST.json').read_bytes()).hexdigest()
                    write('ACTIVATION_BINDING.json',binding)
                    write('NATIVE_MODEL_RECEIPTS.json',{'source':'actual appended resumed turn_context','receipt':actual,'server_weights_attestation':'NOT_AVAILABLE'})
                    (G/'runtime/RESUME_CONTINUATION.json').write_bytes((A/'ACTIVATION_BINDING.json').read_bytes())
                    if p.get('model')!='gpt-6-astra' or p.get('effort')!='ultra':raise RuntimeError('Actual native model/effort mismatch.')
                    entries=p.get('permission_profile',{}).get('file_system',{}).get('entries',[])
                    safe_write=any(e.get('access')=='write' and (e.get('path',{}).get('value',{}).get('kind')=='workspace_roots' if isinstance(e.get('path',{}).get('value'),dict) else str(G).lower() in str(e.get('path',{})).lower()) for e in entries)
                    if p.get('sandbox_policy',{}).get('type')!='workspace-write' and not safe_write:raise RuntimeError('Actual native profile has no workspace write entry; stop without bypass.')
                    if Path(p.get('cwd','')).resolve()!=G.resolve():raise RuntimeError('Actual workspace mismatch.')
                    break
        if proc.poll() is not None:break
        if time.time()>=clock['HARD_END_unix']:timed_out=True;break
        time.sleep(2)
except BaseException as exc:error=repr(exc)
finally:
    for kind,p in [('owned_native_main_tree',proc),('owned_verifier_tree',ver),('owned_readonly_doctor_tree',doctor)]:
        receipt=stop_owned(kind,p)
        if receipt:stop.append(receipt)
    write('NATIVE_PROCESS_STOP.json',{'at_utc':now(),'hard_timeout':timed_out,'native_exit_code':proc.returncode if proc else None,'RUN_ID':RUN,'error':error,'stop_receipts':[s for s in stop if s],'provider_cancellation':'UNKNOWN_WHERE_NO_PROVIDER_RECEIPT','other_project_process_actions':[]})
    print(json.dumps({'native_exit':proc.returncode if proc else None,'hard_timeout':timed_out,'error':error,'bound':binding is not None}))
