from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,urllib.request
A=Path(__file__).resolve().parents[1];rows=[]
def git(cwd,*args):return subprocess.run(['git',*args],cwd=cwd,capture_output=True,check=True).stdout.decode().strip()
for root in ['C:/Users/dell/src/Rethlas','C:/Users/dell/src/Archon-Horizon']:
    remote=git(root,'remote','get-url','origin');head=git(root,'rev-parse','HEAD')
    upstream=git(root,'ls-remote','origin','HEAD').split()[0]
    dirty=git(root,'status','--porcelain=v1','--untracked-files=no').splitlines()
    rows.append({'path':root,'origin':remote,'branch':git(root,'branch','--show-current'),
      'head':head,'upstream_HEAD':upstream,'tracked_dirty_count':len(dirty),'preserved':True})
health=json.loads(urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=10).read())
assert health['status']=='ok'
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'repositories':rows,'updates':0,
 'verifier_health':health,'model_tests':0,'config_changes':0,'restarts':0,'backend_identity':'UNKNOWN'}
(A/'runtime/UPSTREAM_READONLY_BOUNDARY.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,ensure_ascii=False))
