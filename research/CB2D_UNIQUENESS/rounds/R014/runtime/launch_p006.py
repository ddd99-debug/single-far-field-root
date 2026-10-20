from pathlib import Path
import json,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
PY=r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
assert not (R/'P006_LAUNCH.json').exists()
assert json.loads((R/'DISPATCH_GATE.json').read_text())['status']=='OPEN_R014'
c=json.loads((R/'dispatches/P_005/COMPLETION.json').read_text())
assert c['exit_code']==0 and c['final_exists']
assert (ROOT/'results/frozen/P_005/FROZEN_MANIFEST.json').is_file()
p=ROOT/'input/prompts/P_006.md'
put(R/'P006_VISIBLE_PROMPT_AND_DELIVERY.json',{'at_utc':now(),'prompt_saved_before_dispatch':True,'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size,'previous_stage_frozen_manifest_sha256':sha(ROOT/'results/frozen/P_005/FROZEN_MANIFEST.json'),'unchanged_native_permissions':True,'no_coordinator_replay':True,'execution_permission_adjudicated_by_existing_native_tool_policy':True})
argv=[PY,'-X','utf8',str(R/'run_native.py'),'P','P_006']
with (R/'P_006.runner.stdout.log').open('xb') as out,(R/'P_006.runner.stderr.log').open('xb') as err:
 proc=subprocess.Popen(argv,cwd=ROOT,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
put(R/'P006_LAUNCH.json',{'at_utc':now(),'role':'P','stage':'P_006','launcher_pid':proc.pid,'argv':argv,'same_identity':True,'new_clock':False})
print(json.dumps({'stage':'P_006','launcher_pid':proc.pid,'prompt_sha256':sha(p)}))
