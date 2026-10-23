"""Administrative native worker provisioning and one bounded whole-consumer dispatch."""
import json,os,subprocess
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution import layout as L,scaffold as S
from pharos import codex
root=Path.cwd();a=root/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022';name='closuregate';home=root/'workers'/name
assert not home.exists(),'Refuse duplicate worker provisioning'
wl=L.WorkerLayout(home);wl.local_memory.mkdir(parents=True);wl.logs.mkdir();S.symlink(L.worker_md(),home/'AGENTS.md');(home/'.agents').mkdir();S.symlink(L.worker_skills_dir(),home/'.agents/skills');S.write_codex_config(wl);codex.provision_codex_home(wl.codex_home)
S.atomic_write(wl.role,'MODEL=gpt-6-astra\nREASONING_EFFORT=max\nROLE=max\nPHAROS_AUTHOR='+name+'\n');S.atomic_write(wl.status,json.dumps({'worker':name,'state':'created','round':0},indent=2))
meta=json.loads((root/'project.json').read_text());assert name not in meta['workers'];meta['workers'].append(name);meta.setdefault('stage_worker_rosters',{})['20261023T132100Z']=[name];S.atomic_write(root/'project.json',json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
task=a/'TASK_closuregate_deep5_whole.md';target=root.name+'/'+name
subprocess.run(['pharos','assign',target,'--file',str(task)],check=True);assert task.read_bytes()==(home/'TASK.md').read_bytes()
env=os.environ.copy();env['PHAROS_MAX_ROUNDS']='1';q=subprocess.run(['pharos','start',target],env=env,capture_output=True,text=True,check=True)
p=a/'parallel24_roster.json';ro=json.loads(p.read_text());ro['workers'].append(dict(actor=name,round=1,task='R1 sole entire R5 actual analytic common-deep family consumer',task_file=str(task.relative_to(root)),preserve=False,count_as_research=False,role_kind='verification_only_whole_consumer',launched_utc=datetime.now(timezone.utc).isoformat(),launch_result=q.stdout.strip()))
S.atomic_write(p,json.dumps(ro,ensure_ascii=False,indent=2)+'\n');print(q.stdout.strip())
print('Same current model/account native provision; one verifier unchanged; auxiliary gate consumer excluded from target research count.')
