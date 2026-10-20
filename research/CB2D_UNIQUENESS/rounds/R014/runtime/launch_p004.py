from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
PY=r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
assert not (R/'P004_LAUNCH.json').exists()
assert json.loads((R/'DISPATCH_GATE.json').read_text())['status']=='OPEN_R014'
for stage in ['MAIN_003','P_003']:
 c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text())
 assert c['exit_code']==0 and c['final_exists']
src=ROOT/'results/frozen/MAIN_003';dst=ROOT/'native/P/input/inbox/MAIN_003'
assert not dst.exists();shutil.copytree(src,dst)
readpaths=[
 ROOT/'results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md',
 ROOT/'results/frozen/P_003/C002_RECONSTRUCTION_003.md',
 ROOT/'results/frozen/P_003/FIRST_REPORT_003.md',
 ROOT/'results/frozen/P_003/PHYSICAL_UNITS_CORRECTION_003.md']
put(R/'COORDINATOR_MAIN003_P003_READ_RECEIPT.json',{'at_utc':now(),'reader':'outer coordinator /root','full_text_read':True,'scope':'Proofs read in sequential untruncated chunks, first report and separate physical-units contribution read in full. Author contribution not accepted merely by review agreement.','files':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size} for p in readpaths]})
p=ROOT/'input/prompts/P_004.md'
put(R/'P004_VISIBLE_PROMPT_AND_DELIVERY.json',{'at_utc':now(),'prompt_saved_before_dispatch':True,'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size,'delivered_freeze':str(dst),'manifest_sha256':sha(src/'FROZEN_MANIFEST.json'),'delivery_is_not_read_receipt':True})
argv=[PY,'-X','utf8',str(R/'run_native.py'),'P','P_004']
with (R/'P_004.runner.stdout.log').open('xb') as out,(R/'P_004.runner.stderr.log').open('xb') as err:
 proc=subprocess.Popen(argv,cwd=ROOT,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
put(R/'P004_LAUNCH.json',{'at_utc':now(),'role':'P','stage':'P_004','launcher_pid':proc.pid,'argv':argv,'same_identity':True,'new_clock':False})
print(json.dumps({'stage':'P_004','launcher_pid':proc.pid,'prompt_sha256':sha(p)}))
