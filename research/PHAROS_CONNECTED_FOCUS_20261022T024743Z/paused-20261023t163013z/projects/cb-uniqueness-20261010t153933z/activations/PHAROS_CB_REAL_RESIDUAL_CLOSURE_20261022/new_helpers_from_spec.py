"""Administrative native allocation from an explicit main-authored spec, not mathematics."""
import json,os,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2];a=root/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022';p=a/'parallel24_roster.json';r=json.loads(p.read_text())
for u in json.loads((a/sys.argv[1]).read_text()):
 stem=u['stem'];pf=a/(stem+'.pid')
 assert not pf.exists() and not any(v['stem']==stem for v in r['helpers']), 'Refuse duplicate launch'
 env=os.environ.copy();env['PYTHONUNBUFFERED']='1'
 with (a/(stem+'.launch.log')).open('w') as log:
  child=subprocess.Popen(['pharos','sub',root.name,(a/(stem+'.txt')).read_text()],stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,env=env,cwd=root)
 pf.write_text(str(child.pid)+'\n')
 r['helpers'].append(dict(u,actor=stem,preserve=False,reuse=False,launched_utc=datetime.now(timezone.utc).isoformat()))
 atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(stem,child.pid,flush=True)
