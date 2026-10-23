"""Administrative dispatch of explicit main-authored tasks; no mathematical computation."""
import json,os,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2];a=root/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022'
p=a/'parallel24_roster.json';r=json.loads(p.read_text())
for u in json.loads((a/(sys.argv[1] if len(sys.argv)>1 else 'worker_followups_1256.json')).read_text()):
 h=root/'workers'/u['actor'];pf=h/'.pid'
 if pf.exists():
  st=subprocess.run(['ps','-p',pf.read_text().strip(),'-o','stat='],capture_output=True,text=True).stdout.strip()
  if st and not st.startswith('Z'):raise SystemExit('Refuse healthy live worker '+u['actor'])
 assert (root/u['previous']).exists()
 target=root.name+'/'+u['actor'];task=a/u['file']
 subprocess.run(['pharos','assign',target,'--file',str(task)],check=True)
 assert task.read_bytes()==(h/'TASK.md').read_bytes()
 env=os.environ.copy();env['PHAROS_MAX_ROUNDS']=str(u['round'])
 launch=subprocess.run(['pharos','start',target],env=env,capture_output=True,text=True,check=True)
 w=next(v for v in r['workers'] if v['actor']==u['actor'])
 w.update(round=u['round'],task=u['task'],task_file=str(task.relative_to(root)),previous_complete_report=u['previous'],previous_main_receipt=u.get('previous_main_receipt','See main complete reception record for '+u['previous']),launched_utc=datetime.now(timezone.utc).isoformat(),launch_result=launch.stdout.strip(),preserve=False,pending_native_launch=False)
 atomic_write(p,json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(launch.stdout.strip(),flush=True)
