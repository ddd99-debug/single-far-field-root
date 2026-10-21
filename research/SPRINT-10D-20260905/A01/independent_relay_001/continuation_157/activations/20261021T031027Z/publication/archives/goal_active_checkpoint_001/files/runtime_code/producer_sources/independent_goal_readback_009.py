"""Independent read-only client confirms own Goal; preserve all earlier failed reads."""
from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,threading,queue,time,hashlib,os
A=Path(__file__).resolve().parents[2];R=A/'runtime';D=R/'goal_amendment';O=A/'native/generation/results/c157'
outpath=D/'C157_GOAL_INDEPENDENT_READBACK_009.json'
assert not outpath.exists()
p=subprocess.Popen([r'C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe','app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding='utf8',cwd=A,creationflags=subprocess.CREATE_NO_WINDOW)
q=queue.Queue()
def r():
 for l in p.stdout:q.put(l)
 q.put(None)
threading.Thread(target=r,daemon=True).start()
def call(i,m,params):
 p.stdin.write(json.dumps({'id':i,'method':m,'params':params})+'\n');p.stdin.flush();end=time.monotonic()+30
 while time.monotonic()<end:
  try:l=q.get(timeout=.2)
  except queue.Empty:continue
  assert l is not None
  v=json.loads(l)
  if v.get('id')==i:return v
 raise TimeoutError(m)
try:
 init=call(1,'initialize',{'clientInfo':{'name':'c157_goal_independent_readback','version':'1'},'capabilities':{'experimentalApi':True}})
 p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
 request={'threadId':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c'}
 out=call(2,'thread/goal/get',request)
 goal=out['result']['goal']
 assert goal['threadId']==request['threadId'] and goal['status']=='active'
 expected=json.loads((D/'C157_SET_REQUEST.json').read_bytes())['params']['objective']
 assert goal['objective']==expected
 record={'at':datetime.now(timezone.utc).isoformat(),'request':{'method':'thread/goal/get','params':request},
  'goal_get_actual_return':out,'model_calls':0,'mutations':0,'independent_client_pid':p.pid,
  'single_author_writer_untouched':True,'objective_matches_request':True}
 outpath.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
 print(json.dumps({'goal_id':goal['threadId'],'status':goal['status'],'independent_readback_sha256':hashlib.sha256(outpath.read_bytes()).hexdigest(),'at':record['at']}))
finally:
 p.stdin.close();p.wait(timeout=20)
 (D/'GOAL_INDEPENDENT_READBACK_CLIENT_EXIT_009.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'pid':p.pid,'exit_code':p.returncode,'model_calls':0},indent=2)+'\n',encoding='utf8')
# Public, task-owned coordinator evidence inside the author's authorised workspace.
release={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z',
 'goal_id':goal['threadId'],'native_goal_id':goal['threadId'],'status':goal['status'],
 'goal_readback_active':True,'fixed_research_deadline':None,'new_author':False,
 'independent_readback_sha256':hashlib.sha256(outpath.read_bytes()).hexdigest(),
 'authority_commit':'bacb482f252ff18eca4e468414f1781671df81d4',
 'no_repeat_anchor_or_fit':True}
(O/'C157_GOAL_CONTINUATION_RELEASE.json').write_text(json.dumps(release,indent=2)+'\n',encoding='utf8')
dest=A/'native/generation/data/c157.goal_amendment';dest.mkdir(exist_ok=True)
for name in ('HANDOFF.md','ADDENDUM.md','GOAL_SPEC.json','FUTURE_EXECUTION_POLICY.md','CHECKSUMS.sha256'):
 source=A/'inputs/amendments/GOAL_DRIVEN_20261021'/name
 target=dest/name
 assert not target.exists()
 target.write_bytes(source.read_bytes())

