from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
PY=r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
assert not (R/'MAIN005_LAUNCH.json').exists()
assert json.loads((R/'DISPATCH_GATE.json').read_text())['status']=='OPEN_R014'
for stage in ['MAIN_004','P_004','C_004','R_004','R_005']:
 c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text())
 assert c['exit_code']==0 and c['final_exists']
rows=[]
for stage in ['P_004','C_004','R_004','R_005']:
 src=ROOT/'results/frozen'/stage;dst=ROOT/'native/generation/input/inbox'/stage
 assert src.is_dir() and not dst.exists()
 shutil.copytree(src,dst)
 rows.append({'stage':stage,'destination':str(dst),'manifest_sha256':sha(src/'FROZEN_MANIFEST.json')})
p=ROOT/'input/prompts/MAIN_005.md'
put(R/'MAIN005_VISIBLE_PROMPT_AND_DELIVERY.json',{'at_utc':now(),'prompt_saved_before_dispatch':True,'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size,'delivered_freezes':rows,'delivery_is_not_read_receipt':True})
argv=[PY,'-X','utf8',str(R/'run_native.py'),'main','MAIN_005']
with (R/'MAIN_005.runner.stdout.log').open('xb') as out,(R/'MAIN_005.runner.stderr.log').open('xb') as err:
 proc=subprocess.Popen(argv,cwd=ROOT,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
put(R/'MAIN005_LAUNCH.json',{'at_utc':now(),'role':'main','stage':'MAIN_005','launcher_pid':proc.pid,'argv':argv,'same_identity':True,'new_clock':False})
print(json.dumps({'stage':'MAIN_005','launcher_pid':proc.pid,'prompt_sha256':sha(p)}))
