"""Administrative native launch of two distinct whole reviews; no mathematics."""
import json, os, subprocess
from pathlib import Path
from datetime import datetime, timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2]
a=root/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022'
p=a/'parallel24_roster.json'
r=json.loads(p.read_text())
for stem,task,out in [
 ('helper_phase4_whole_1353','Whole actual current finite primal-dual phaseR4','PHASE4_WHOLE_ADVICE.md'),
 ('helper_adjoint6_whole_1353','Whole frozen actual optical-divisor source adjointR6','ADJOINT6_WHOLE_ADVICE.md')]:
 pf=a/(stem+'.pid')
 assert not pf.exists(), 'Refuse duplicate launch'
 env=os.environ.copy(); env['PYTHONUNBUFFERED']='1'
 with (a/(stem+'.launch.log')).open('w') as log:
  child=subprocess.Popen(['pharos','sub',root.name,(a/(stem+'.txt')).read_text()],stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,env=env,cwd=root)
 pf.write_text(str(child.pid)+'\n')
 r['helpers'].append(dict(actor=stem,stem=stem,task=task,output=out,preserve=False,reuse=False,launched_utc=datetime.now(timezone.utc).isoformat()))
 atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 print(stem,child.pid,flush=True)
