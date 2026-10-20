from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
PY=r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
assert not (R/'FOURTH_ATTACK_LAUNCH.json').exists()
assert json.loads((R/'DISPATCH_GATE.json').read_text())['status']=='OPEN_R014'
for stage in ['MAIN_003','P_003','C_003','R_003']:
 c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text())
 assert c['exit_code']==0 and c['final_exists']
 assert (ROOT/'results/frozen'/stage/'FROZEN_MANIFEST.json').exists()
proof=ROOT/'results/frozen/C_003/PERSONAL_CONSTRUCTION_003.md'
assert sha(proof)=='3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4','Final body changed after full read: read before dispatch'
put(R/'COORDINATOR_C003_READ_RECEIPT.json',{'at_utc':now(),'reader':'outer coordinator /root','path':str(proof.relative_to(ROOT)),'sha256':sha(proof),'bytes':proof.stat().st_size,'full_text_read':True,'scope':'Full mathematical body read in untruncated lines 1–420 /421–end while stage completing; exact final frozen hash verified equal. Source-code audit is NOT claimed by this body read.','independent_acceptance':False})
rows=[]
for stage in ['C_003','P_003','R_003']:
 src=ROOT/'results/frozen'/stage;dst=ROOT/'native/generation/input/inbox'/stage
 assert not dst.exists();shutil.copytree(src,dst)
 rows.append({'role':'main','source':str(src.relative_to(ROOT)),'destination':str(dst),'manifest_sha256':sha(src/'FROZEN_MANIFEST.json')})
notes=['COORDINATOR_FULL_SOURCE_SYMBOL_010.md','COORDINATOR_SYMBOL_CERTIFICATE_012.md']
for role in ['generation','C']:
 for name in notes:
  src=ROOT/'results'/name;dst=ROOT/'native'/role/'input/coordinator'/name
  assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
  rows.append({'role':role,'source':str(src.relative_to(ROOT)),'destination':str(dst),'sha256':sha(src)})
 for rel in ['coordinator_probe_010/ACTUAL_SOURCE_SYMBOL.json','coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json']:
  src=ROOT/'results'/rel;dst=ROOT/'native'/role/'input/coordinator'/rel
  assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
  rows.append({'role':role,'source':str(src.relative_to(ROOT)),'destination':str(dst),'sha256':sha(src)})
 for name in ['certify_symbol_011.py','certify_symbol_012.py','SYMBOL_CERTIFICATE_011_FAILURE_AND_012_REPAIR.json']:
  src=R/name;dst=ROOT/'native'/role/'input/coordinator/certificate_scripts'/name
  assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
  rows.append({'role':role,'source':str(src.relative_to(ROOT)),'destination':str(dst),'sha256':sha(src)})
put(R/'FOURTH_ATTACK_INPUT_DELIVERY.json',{'at_utc':now(),'files':rows,'delivery_is_not_read_receipt':True,'R004_P004_not_yet_delivered':True})
jobs=[('main','MAIN_004'),('C','C_004')]
put(R/'FOURTH_ATTACK_VISIBLE_PROMPTS.json',{'at_utc':now(),'saved_before_any_dispatch':True,'prompts':[{'role':role,'stage':stage,'path':'input/prompts/'+stage+'.md','bytes':(ROOT/'input/prompts'/f'{stage}.md').stat().st_size,'sha256':sha(ROOT/'input/prompts'/f'{stage}.md')} for role,stage in jobs]})
launched=[]
for role,stage in jobs:
 argv=[PY,'-X','utf8',str(R/'run_native.py'),role,stage]
 with (R/f'{stage}.runner.stdout.log').open('xb') as out,(R/f'{stage}.runner.stderr.log').open('xb') as err:
  proc=subprocess.Popen(argv,cwd=ROOT,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
 launched.append({'at_utc':now(),'role':role,'stage':stage,'launcher_pid':proc.pid,'argv':argv})
put(R/'FOURTH_ATTACK_LAUNCH.json',{'at_utc':now(),'launches':launched,'P004_R004_in_flight':True,'maximum_owned_model_roles':4,'original_window_restarted':False,'main_identity_unchanged':True})
print(json.dumps({'delivery_entries':len(rows),'launches':launched}))
