"""Administrative native helper allocation, explicit bounded main tasks only."""
import json,os,subprocess,time
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2];a=root/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022';p=a/'parallel24_roster.json';r=json.loads(p.read_text())
for stem,task,out in [('helper_adj4_whole_1259','Whole new R4 strong augmented range and physical profile price','ADJOINT4_WHOLE_ADVICE.md'),('helper_price4_whole_1259','Whole actual signed phase and canonical price R4','PRICE4_WHOLE_ADVICE.md'),('helper_r49_whole_1259','Whole actual new-radial optical qualification R49','R49_WHOLE_ADVICE.md')]:
 pf=a/(stem+'.pid');assert not pf.exists(),'Refuse duplicate'
 env=os.environ.copy();env['PYTHONUNBUFFERED']='1'
 with (a/(stem+'.launch.log')).open('w') as log:
  child=subprocess.Popen(['pharos','sub',root.name,(a/(stem+'.txt')).read_text()],stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,env=env,cwd=root)
 pf.write_text(str(child.pid)+'\n')
 r['helpers'].append(dict(actor=stem,stem=stem,task=task,output=out,preserve=False,reuse=False,launched_utc=datetime.now(timezone.utc).isoformat()))
 atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(stem,child.pid,flush=True)
