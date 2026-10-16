import json, os, subprocess, sys, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path

R=Path(__file__).resolve().parent
G=R/'native/generation'
V=R/'native/verification'
EXE=Path(r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe')
VP=Path(r'C:\Users\dell\src\Rethlas\agents\verification\.venv-win\Scripts\python.exe')
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
env=os.environ.copy()
env.update({'PYTHONIOENCODING':'utf-8','VERIFY_PROOF_URL':'http://127.0.0.1:8193/verify','CODEX_BIN':str(EXE),'CODEX_MODEL':'gpt-6-astra','CODEX_REASONING_EFFORT':'ultra','CODEX_TIMEOUT_SECONDS':str(max(1,int(clock['HARD_END_unix']-time.time())))})
def now(): return datetime.now(timezone.utc).isoformat()
def write(name,obj): (R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
if (R/'PROJECT_BINDING.json').exists():
    raise SystemExit('Binding already exists: do not duplicate or reset. Inspect/resume the original native session.')
try:
    urllib.request.urlopen('http://127.0.0.1:8193/health',timeout=2)
    raise SystemExit('Port 8193 already in use; refusing reuse or restart.')
except OSError: pass
vlog=(R/'VERIFIER_SERVER.log').open('wb')
ver=subprocess.Popen([str(VP),'-m','uvicorn','api.server:app','--host','127.0.0.1','--port','8193'],cwd=V,env=env,stdout=vlog,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
write('VERIFIER_PROCESS.json',{'pid':ver.pid,'created_at_utc':now(),'cwd':str(V),'endpoint':'http://127.0.0.1:8193','owned_by_task':'CB2D-R001-20261016'})
health=None
for _ in range(30):
    if ver.poll() is not None: raise SystemExit('Dedicated native verifier startup failed; inspect log.')
    try:
        with urllib.request.urlopen('http://127.0.0.1:8193/health',timeout=2) as resp: health=json.load(resp)
        break
    except OSError: time.sleep(1)
if health is None: raise SystemExit('Dedicated verifier did not become healthy.')
write('VERIFIER_HEALTH.json',health)
if health.get('model')!='gpt-6-astra' or health.get('reasoning_effort')!='ultra': raise SystemExit('Verifier model pair mismatch.')
cmd=[str(EXE),'exec','--ignore-user-config','--dangerously-bypass-approvals-and-sandbox','--skip-git-repo-check','--json','-C',str(G),'-m','gpt-6-astra','-c','model_reasoning_effort="ultra"','-c','features.multi_agent=true','-c','agents.max_threads=4','-c','agents.max_depth=1','-c','agents.default_subagent_model="gpt-6-astra"','-c','agents.default_subagent_reasoning_effort="ultra"','-c','mcp_servers.reasoning_agent.command='+json.dumps(str(Path(r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe')).replace('\\','/')),'-c','mcp_servers.reasoning_agent.args=['+json.dumps(str(G/'mcp/server.py').replace('\\','/'))+']','-c','mcp_servers.reasoning_agent.tool_timeout_sec=3600','-o',str(R/'NATIVE_MAIN_FINAL.md'),'-']
write('NATIVE_MAIN_DISPATCH.json',{'started_at_utc':now(),'command':cmd,'prompt_file':'NATIVE_MAIN_PROMPT.md','environment_overrides':{k:env[k] for k in ['VERIFY_PROOF_URL','CODEX_MODEL','CODEX_REASONING_EFFORT','CODEX_TIMEOUT_SECONDS']},'max_active_roles':4})
err=(R/'NATIVE_MAIN.stderr.log').open('wb')
out=(R/'NATIVE_MAIN.events.jsonl').open('wb')
proc=subprocess.Popen(cmd,cwd=G,env=env,stdin=subprocess.PIPE,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
write('NATIVE_MAIN_PROCESS.json',{'pid':proc.pid,'started_at_utc':now(),'cwd':str(G),'owned_verifier_pid':ver.pid,'command':cmd})
proc.stdin.write((R/'NATIVE_MAIN_PROMPT.md').read_bytes());proc.stdin.close()
bound=False
while proc.poll() is None and time.time()<clock['HARD_END_unix']:
    if not bound:
        for line in (R/'NATIVE_MAIN.events.jsonl').read_text(encoding='utf-8',errors='replace').splitlines():
            try: item=json.loads(line)
            except json.JSONDecodeError: continue
            if item.get('type')=='thread.started':
                goal=json.loads((R/'GOAL_CREATE_RESPONSE.json').read_text(encoding='utf-8'))['actual_create_goal_response']['goal']
                write('PROJECT_BINDING.json',{'task':'CB2D-R001-20261016','fixed_commit':'dc01325b6479331ee2a272a5f96cfba102964387','RUN_ID':item['thread_id'],'native_main_response':item,'goal_thread_id':goal['threadId'],'T0_unix':clock['T0_unix'],'HARD_END_unix':clock['HARD_END_unix'],'native_problem_id':'cb2d/CB2D-R001-20261016','native_problem_created':'PENDING_REAL_MEMORY_INIT_RESPONSE','workspace':str(G),'publication_branch':'root/cb2d-r001-20261016','endpoint':'http://127.0.0.1:8193','bound_at_utc':now()})
                bound=True
                break
    time.sleep(2)
timed_out=proc.poll() is None
stop=[]
if timed_out:
    r=subprocess.run(['taskkill','/PID',str(proc.pid),'/T','/F'],capture_output=True)
    stop.append({'kind':'owned_native_main_tree','pid':proc.pid,'returncode':r.returncode,'stdout':r.stdout.decode(errors='replace'),'stderr':r.stderr.decode(errors='replace')})
    proc.wait(timeout=30)
if ver.poll() is None:
    r=subprocess.run(['taskkill','/PID',str(ver.pid),'/T','/F'],capture_output=True)
    stop.append({'kind':'owned_verifier_tree','pid':ver.pid,'returncode':r.returncode,'stdout':r.stdout.decode(errors='replace'),'stderr':r.stderr.decode(errors='replace')})
write('NATIVE_PROCESS_STOP.json',{'at_utc':now(),'hard_timeout':timed_out,'native_exit_code':proc.returncode,'native_bound':bound,'stop_receipts':stop,'provider_cancellation':'UNKNOWN_IF_ANY_REQUEST_WAS_IN_FLIGHT','shared_8092_touched':False})
print(json.dumps({'native_exit':proc.returncode,'hard_timeout':timed_out,'bound':bound}))
