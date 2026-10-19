from pathlib import Path
import subprocess,json,datetime,urllib.request
R=Path(__file__).resolve().parent
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'changes_to_environment':False,'model_test_requests':0}
for name,path in [('Rethlas',r'C:\Users\dell\src\Rethlas'),('Horizon',r'C:\Users\dell\src\Archon-Horizon')]:
 d={}
 for key,args in [('head',['rev-parse','HEAD']),('branch',['branch','--show-current']),('remote',['remote','get-url','origin']),('status',['status','--porcelain=v1','-uno']),('upstream',['ls-remote','origin','HEAD'])]:
  try:
   x=subprocess.run(['git','-C',path,*args],capture_output=True,timeout=30);d[key]={'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')}
  except Exception as e:d[key]={'error':repr(e)}
 out[name]=d
try:
 with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=8) as x:out['verifier_health']={'status':x.status,'body':x.read().decode()}
except Exception as e:out['verifier_health']={'error':repr(e)}
(R/'ENVIRONMENT_READONLY.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))

