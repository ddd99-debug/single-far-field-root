from pathlib import Path
import json,datetime,hashlib,re
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'runtime';REPO=ROOT.parents[3]
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
warnings=[]
for stage in ['A_001','B_001','C_001','MAIN_001']:
 p=RT/'dispatches'/stage/'stderr.log'; b=p.read_bytes();lines=b.decode('utf-8',errors='replace').splitlines()
 groups={}
 for line in lines:
  text=re.sub(r'^\S+\s+(?:WARN|ERROR)\s+','',line)
  groups[text]=groups.get(text,0)+1
 warnings.append({'stage':stage,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'messages':[{'message':k,'count':v} for k,v in groups.items()]})
put(RT/'RUNTIME_WARNINGS_FIRST_STAGE.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stages':warnings,'scope':'Native stderr preserved; repeated durable-rollout projection warnings do not become success receipts. Public prompt bytes were independently read from native rollout files. No database or shared service repair attempted.'})
files=[ROOT/'CHECKPOINT_001.md']
files+=list((ROOT/'results/frozen').rglob('*'))+list((ROOT/'results/coordinator').rglob('*'))
files+=list((ROOT/'input').rglob('*'))+list((ROOT/'delivery').glob('*'))
files += [p for p in RT.glob('*') if p.is_file() and p.suffix in {'.py','.json','.md'} and p.name not in {'DISPATCH_GATE.json','PROTECTED_ENTRY_BASELINE.json'}]
for stage in ['A_001','B_001','C_001','MAIN_001']:
 files += [RT/'dispatches'/stage/name for name in ['ACTUAL_VISIBLE_PROMPT.md','COMPLETION.json','DISPATCH.json','FINAL.md','PROCESS.json','PROMPT_MANIFEST.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','VISIBLE_DISPATCH_AUDIT.json','stderr.log']]
for stage in ['B_002','MAIN_002','C_002','R1_002']:
 files += [RT/'dispatches'/stage/name for name in ['ACTUAL_VISIBLE_PROMPT.md','DISPATCH.json','PROCESS.json','PROMPT_MANIFEST.json','PUBLIC_EXPORT_SCOPE.json','VISIBLE_DISPATCH_AUDIT.json']]
files+=list((RT/'owned').glob('*.json'))+list((RT/'sessions').glob('*.json'))
files+=[ROOT/'native/R1/AGENTS.md',ROOT/'native/R1/input/EXACT_INPUTS.json',ROOT/'native/R1/input/FAILURE_AND_PERSISTENCE_LIMITS.md']
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file() and '__pycache__' not in p.parts))
put(RT/'FIRST_CHECKPOINT_SELECTION.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':paths,'live_stage_results_excluded':True,'hidden_model_reasoning_excluded':True})
print(json.dumps({'files_selected':len(paths)}))
