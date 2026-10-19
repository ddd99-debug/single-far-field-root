from pathlib import Path
import json,datetime,sys,hashlib
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'runtime';REPO=ROOT.parents[3]
tag=sys.argv[1];assert tag in {'MATH_FINAL','STOP_ARCHIVE','RECEIPT_SEAL'}
if tag!='MATH_FINAL':assert (ROOT/'delivery/STOP_EVIDENCE.json').exists()
public=['ACTUAL_VISIBLE_PROMPT.md','COMPLETION.json','DISPATCH.json','FINAL.md','PROCESS.json','PROMPT_MANIFEST.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','VISIBLE_DISPATCH_AUDIT.json','stderr.log']
files=[p for p in ROOT.iterdir() if p.is_file() and p.suffix in {'.md','.json'}]
for name in ['results/frozen','results/coordinator','reviews','input','delivery']:
 files+=list((ROOT/name).rglob('*'))
files += [p for p in RT.iterdir() if p.is_file() and p.suffix in {'.py','.json','.md'} and p.name not in {'PROTECTED_ENTRY_BASELINE.json'}]
stages=[]
for d in sorted((RT/'dispatches').iterdir()):
 if not (d/'DISPATCH.json').exists():continue
 comp=json.loads((d/'COMPLETION.json').read_text(encoding='utf-8'))
 assert comp['exit_code']==0 and comp['final_exists'],d.name
 obs=json.loads((d/'PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
 assert any(x.get('type')=='turn.completed' for x in obs['lifecycle']),d.name
 files += [d/name for name in public];stages.append(d.name)
for name in ['owned','sessions','activation_goal_rpc','control_probe_read']:
 files+=list((RT/name).rglob('*'))
if tag!='MATH_FINAL':
 files+=list((RT/'production_goal_rpc').rglob('*'))
 files += [p for p in RT.iterdir() if p.is_file() and p.name.startswith('WATCHDOG') and p.suffix=='.log']
files=[p for p in files if p.is_file() and '__pycache__' not in p.parts]
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files))
manifest={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Core final mathematical documents and exact proof bindings; excludes this manifest and subsequent stop/publication receipts','files':[]}
if tag=='MATH_FINAL':
 for name in ['REPORT.md','PROOF_INVENTORY.md','DEPENDENCIES.md','REVIEW_SCOPE.md','CASE_COVERAGE.md','MAIN_CONFLUENCE.md','DECISION.md','RESUME.md','INPUT_BINDING.json','delivery/PROOF_BINDINGS.json','delivery/FINAL_MATH_DECISION_BINDING.json']:
  p=ROOT/name;b=p.read_bytes();manifest['files'].append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
 mp=ROOT/'delivery/FINAL_DOCUMENT_BINDING.json'
 with mp.open('x',encoding='utf-8') as f:json.dump(manifest,f,ensure_ascii=False,indent=2);f.write('\n')
 paths.append(mp.relative_to(REPO).as_posix())
with (RT/f'{tag}_SELECTION.json').open('x',encoding='utf-8') as f:
 json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted(set(paths)),'stages':stages,'all_native_roles_completed':True,'hidden_model_reasoning_exported':False,'tag':tag},f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'tag':tag,'files_selected':len(set(paths)),'completed_stages':stages}))
