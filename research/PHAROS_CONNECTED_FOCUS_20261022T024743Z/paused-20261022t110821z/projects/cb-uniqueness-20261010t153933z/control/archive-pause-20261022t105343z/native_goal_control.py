"""Administrative native Goal API client; no model turn and no direct database edits."""
import argparse,datetime,json,os,selectors,subprocess,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--pause-after-verified-receipt',type=Path);args=p.parse_args()
root=Path.cwd(); dest=root/'control/archive-pause-20261022t105343z';thread='01a15df5-5e94-7571-ab35-f1ed87484f6c'
if args.pause_after_verified_receipt:
 receipt=args.pause_after_verified_receipt.resolve(); receipt.relative_to(root)
 if not receipt.is_file():raise SystemExit('Verified upload receipt must exist before pause.')
 # Human/operator selects this exact receipt only AFTER confirming its verification content.
 mode='pause'
else:mode='read_only'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');log=dest/f'goal_{mode}_{stamp}.json';err=open(dest/f'goal_{mode}_{stamp}.stderr','w')
exe='/home/ddd/src/Pharos/runtime/codex-npm/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex'
env=os.environ.copy();env['CODEX_HOME']=str(root/'.codex-home')
proc=subprocess.Popen([exe,'app-server','--stdio'],cwd=root,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True,bufsize=1)
sel=selectors.DefaultSelector();sel.register(proc.stdout,selectors.EVENT_READ);record={'mode':mode,'threadId':thread,'time':stamp,'requests':[],'responses':[]}
def call(i,method,params):
 msg={'id':i,'method':method,'params':params};record['requests'].append(msg);proc.stdin.write(json.dumps(msg)+'\n');proc.stdin.flush();deadline=time.monotonic()+25
 while time.monotonic()<deadline:
  if not sel.select(max(0,deadline-time.monotonic())):break
  line=proc.stdout.readline()
  if not line:break
  try:r=json.loads(line)
  except json.JSONDecodeError:continue
  record['responses'].append(r)
  if r.get('id')==i:
   if 'error' in r:raise RuntimeError(json.dumps(r['error']))
   return r['result']
 raise TimeoutError(method)
try:
 call(1,'initialize',{'clientInfo':{'name':'pharos_main_drain','version':'1'},'capabilities':{'experimentalApi':True}})
 proc.stdin.write(json.dumps({'method':'initialized','params':{}})+'\n');proc.stdin.flush()
 before=call(2,'thread/goal/get',{'threadId':thread});record['before']=before
 if mode=='pause':
  record['receipt']=str(receipt.relative_to(root));record['set']=call(3,'thread/goal/set',{'threadId':thread,'status':'paused'})
  record['after']=call(4,'thread/goal/get',{'threadId':thread})
 print(json.dumps({'mode':mode,'goal':record.get('after',before),'record':str(log.relative_to(root))},ensure_ascii=False))
finally:
 log.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');sel.close()
 if proc.stdin:proc.stdin.close()
 try:proc.wait(timeout=3)
 except subprocess.TimeoutExpired:proc.terminate();proc.wait(timeout=3)
 err.close()
