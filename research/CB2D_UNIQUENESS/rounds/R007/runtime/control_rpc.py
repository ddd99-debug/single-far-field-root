"""Task-owned stdio client for the installed, generated app-server protocol.
No daemon changes, database access, thread start/resume, or model calls. Status-only activation of the existing Goal is authorized by the R007 user request.
"""
import json,subprocess,threading,queue,time,datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
EXE=Path(r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe')
GOAL='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
MAIN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(path,obj):
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
class Client:
 def __init__(self,name):
  self.path=ROOT/'runtime'/name;self.path.mkdir(parents=True,exist_ok=True)
  self.log=(self.path/'RPC.jsonl').open('x',encoding='utf-8');self.seq=0;self.q=queue.Queue()
  self.err=(self.path/'stderr.log').open('xb')
  self.argv=[str(EXE),'app-server','--listen','stdio://']
  self.proc=subprocess.Popen(self.argv,cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=self.err,creationflags=subprocess.CREATE_NO_WINDOW)
  put(self.path/'PROCESS.json',{'pid':self.proc.pid,'argv':self.argv,'started_at':now(),'owned_by':'CB2D-R007','models_launched':False})
  def reader():
   for raw in self.proc.stdout:
    try:self.q.put(json.loads(raw))
    except ValueError:self.q.put({'unparsed_stdout':raw.decode(errors='replace')})
  threading.Thread(target=reader,daemon=True).start()
  self.request('initialize',{'clientInfo':{'name':'cb2d_r007_control','version':'1.0.0'},'capabilities':{'experimentalApi':True}})
  self.send({'method':'initialized','params':{}})
 def record(self,direction,data):
  self.log.write(json.dumps({'at_utc':now(),'direction':direction,'data':data},ensure_ascii=False)+'\n');self.log.flush()
 def send(self,data):
  self.record('send',data);self.proc.stdin.write((json.dumps(data)+'\n').encode());self.proc.stdin.flush()
 def request(self,method,params,timeout=15):
  allowed={'initialize','thread/read','thread/goal/get','thread/goal/set'}
  if method not in allowed:raise RuntimeError('method outside recovery control allowlist')
  if method=='thread/goal/set' and params not in ({'threadId':GOAL,'status':'paused'},{'threadId':GOAL,'status':'active'}):raise RuntimeError('Only user-authorized status-only activation/pause of bound Goal permitted')
  if method in {'thread/goal/get','thread/read'} and params.get('threadId') not in {GOAL,MAIN}:raise RuntimeError('unbound identity')
  self.seq+=1;rid=self.seq;self.send({'id':rid,'method':method,'params':params})
  end=time.monotonic()+timeout
  while time.monotonic()<end:
   try:data=self.q.get(timeout=max(.01,end-time.monotonic()))
   except queue.Empty:break
   self.record('receive',data)
   if data.get('id')==rid:
    if 'error' in data:raise RuntimeError(json.dumps(data['error']))
    return data['result']
  raise TimeoutError(method)
 def close(self):
  self.proc.stdin.close()
  try:self.proc.wait(timeout=5)
  except subprocess.TimeoutExpired:self.proc.terminate();self.proc.wait(timeout=5)
  put(self.path/'STOP.json',{'at_utc':now(),'pid':self.proc.pid,'returncode':self.proc.returncode,'only_owned_stdio_client':True})
  self.log.close();self.err.close()
if __name__=='__main__':
 c=None
 try:
  c=Client('control_probe_read')
  g=c.request('thread/goal/get',{'threadId':GOAL})
  m=c.request('thread/read',{'threadId':MAIN,'includeTurns':False})
  put(c.path/'READ_RESULTS.json',{'at_utc':now(),'goal':g,'main':m})
  print(json.dumps({'goal':g,'main_id':m.get('thread',{}).get('id'),'main_status':m.get('thread',{}).get('status')},ensure_ascii=False))
 except Exception as e:
  put(ROOT/'runtime/control_probe_read/ERROR.json',{'at_utc':now(),'error':repr(e)});print(repr(e))
 finally:
  if c:c.close()
