from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
PY=r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
assert not (R/'R005_LAUNCH.json').exists()
assert json.loads((R/'DISPATCH_GATE.json').read_text())['status']=='OPEN_R014'
for stage in ['R_004','C_003']:
 c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text())
 assert c['exit_code']==0 and c['final_exists']
src=ROOT/'results/frozen/C_003';dst=ROOT/'native/R/input/inbox/C_003'
assert not dst.exists();shutil.copytree(src,dst)
readpaths=[ROOT/'results/frozen/R_004/FIRST_REPORT_004.md',ROOT/'results/frozen/R_004/SYMBOL_CERTIFICATE_CHALLENGE_004.md']
put(R/'COORDINATOR_R004_READ_RECEIPT.json',{'at_utc':now(),'reader':'outer coordinator /root','full_text_read':True,'scope':'Frozen first report and full completed challenge read in untruncated chunks; extra endpoint arithmetic remains R-authored evidence, not two-fresh review.','files':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size} for p in readpaths]})
p=ROOT/'input/prompts/R_005.md'
put(R/'R005_VISIBLE_PROMPT_AND_DELIVERY.json',{'at_utc':now(),'prompt_saved_before_dispatch':True,'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size,'delivered_freeze':str(dst),'manifest_sha256':sha(src/'FROZEN_MANIFEST.json'),'delivery_is_not_read_receipt':True})
argv=[PY,'-X','utf8',str(R/'run_native.py'),'R','R_005']
with (R/'R_005.runner.stdout.log').open('xb') as out,(R/'R_005.runner.stderr.log').open('xb') as err:
 proc=subprocess.Popen(argv,cwd=ROOT,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
put(R/'R005_LAUNCH.json',{'at_utc':now(),'role':'R','stage':'R_005','launcher_pid':proc.pid,'argv':argv,'same_identity':True,'new_clock':False})
print(json.dumps({'stage':'R_005','launcher_pid':proc.pid,'prompt_sha256':sha(p)}))
