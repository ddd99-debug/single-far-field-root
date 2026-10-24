from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,threading,queue,time,hashlib
A=Path(__file__).resolve().parents[1];W=A/'native/review_001'
exe='C:/Users/dell/AppData/Local/OpenAI/Codex/bin/6257d9e8f63c0f2b/codex.exe'
disabled=['memory_init','memory_query','memory_append','validate_verification_output','write_verification_output','search_arxiv_theorems']
ov={'model':'gpt-6-astra','model_reasoning_effort':'ultra','features.multi_agent':False,'features.multi_agent_v2':False,'agents.enabled':False,'mcp_servers.verification_agent.disabled_tools':disabled,'mcp_servers.verification_agent.args':[str(W/'mcp/server.py')],'mcp_servers.verification_agent.cwd':str(W/'.codex')}
cmd=[exe,'app-server','--stdio','--disable','multi_agent','--disable','multi_agent_v2']
for k,v in ov.items():cmd+=['-c',k+'='+json.dumps(v)]
p=subprocess.Popen(cmd,cwd=W,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW);q=queue.Queue()
def rd():
 for l in p.stdout:q.put(l)
 q.put(None)
threading.Thread(target=rd,daemon=True).start()
def rpc(i,m,x):
 p.stdin.write(json.dumps({'id':i,'method':m,'params':x})+'\n');p.stdin.flush();end=time.monotonic()+30
 while time.monotonic()<end:
  try:l=q.get(timeout=.2)
  except queue.Empty:continue
  assert l is not None
  v=json.loads(l)
  if v.get('id')==i:
   assert 'error' not in v,v;return v['result']
 raise TimeoutError(m)
out={'at':datetime.now(timezone.utc).isoformat(),'model_requests':0,'registration_attempts':0,'native_workflow_status':'BLOCKED_INHERITED_NOT_RETRIED','protected_state_mutations':0}
try:
 rpc(1,'initialize',{'clientInfo':{'name':'w2_public_review_readonly_gate','version':'1'},'capabilities':{'experimentalApi':True}});p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 cfg=rpc(2,'config/read',{'cwd':str(W),'includeLayers':False})['config'];c=cfg.get('mcp_servers',{}).get('verification_agent',{})
 out.update({'argv':cmd,'model':cfg.get('model'),'effort':cfg.get('model_reasoning_effort'),'features':{k:cfg.get('features',{}).get(k)for k in ['multi_agent','multi_agent_v2']},'agents_enabled':cfg.get('agents',{}).get('enabled'),'effective_public_role_approval_policy':cfg.get('approval_policy'),'mcp':{k:c.get(k)for k in ['command','args','cwd','disabled_tools']},'official_agent_sha256':hashlib.sha256((W/'AGENTS.md').read_bytes()).hexdigest(),'native_registration_approved_now':'NOT_ESTABLISHED; previous concrete denial retained','allowed_review':'public mathematical review only; no memory/validation/persistence replay','shared_config_changed':False,'approval_overrides':False})
 assert out['model']=='gpt-6-astra'and out['effort']=='ultra'
 assert out['features']=={'multi_agent':False,'multi_agent_v2':False}and out['agents_enabled']is False
 assert set(disabled)<=set(c.get('disabled_tools',[]));assert Path(c['command']).is_file()
 out['capability_gate']='PASS_FOR_PUBLIC_MATH_ONLY_NOT_NATIVE_REGISTRATION'
finally:
 p.stdin.close();p.wait(timeout=20);out['probe_exit']=p.returncode
 (A/'runtime/PUBLIC_REVIEW_CAPABILITY.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(out,ensure_ascii=False))
