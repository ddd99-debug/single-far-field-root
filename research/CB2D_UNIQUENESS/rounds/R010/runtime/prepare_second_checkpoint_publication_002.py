from pathlib import Path
import json,datetime
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'runtime';REPO=ROOT.parents[3]
files=list((ROOT/'results/frozen').rglob('*'))+list((ROOT/'results/coordinator').rglob('*'))+list((ROOT/'reviews').rglob('*'))
files+=list((ROOT/'input').rglob('*'))+list((ROOT/'delivery').glob('*'))
files += [p for p in RT.glob('*') if p.is_file() and p.suffix in {'.py','.json','.md'} and p.name not in {'DISPATCH_GATE.json','PROTECTED_ENTRY_BASELINE.json'}]
for stage in ['B_002','C_002','MAIN_002','R1_002']:
 comp=json.loads((RT/'dispatches'/stage/'COMPLETION.json').read_text());assert comp['exit_code']==0 and comp['final_exists']
 files += [RT/'dispatches'/stage/name for name in ['ACTUAL_VISIBLE_PROMPT.md','COMPLETION.json','DISPATCH.json','FINAL.md','PROCESS.json','PROMPT_MANIFEST.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','VISIBLE_DISPATCH_AUDIT.json','stderr.log']]
files += [RT/'dispatches/MAIN_003'/name for name in ['ACTUAL_VISIBLE_PROMPT.md','DISPATCH.json','PROCESS.json','PROMPT_MANIFEST.json','PUBLIC_EXPORT_SCOPE.json','VISIBLE_DISPATCH_AUDIT.json']]
files+=list((RT/'owned').glob('*.json'))+list((RT/'sessions').glob('*.json'))
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file() and '__pycache__' not in p.parts))
with (RT/'SECOND_CHECKPOINT_SELECTION.json').open('x',encoding='utf-8') as f:
 json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':paths,'live_math_results_excluded':True,'hidden_model_reasoning_excluded':True,'root_adjudication_pending':True},f,indent=2);f.write('\n')
print(json.dumps({'files_selected':len(paths)}))
