from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
files=[ROOT/x for x in ['.gitattributes','TASK.md','REVIEW_AND_SOURCES.md','MANIFEST.json','INPUT_BINDING.json']]
files+=list((ROOT/'input').rglob('*'))
files += [p for p in R.glob('*') if p.is_file() and p.suffix in {'.py','.json','.txt'} and p.name not in {'DISPATCH_GATE.json','WATCHDOG_LAUNCH.json'}]
for d in ['control_probe_read','activation_goal_rpc']:
 files+=list((R/d).rglob('*'))
for role in ['generation','A','B','C']:
 files += [ROOT/'native'/role/'AGENTS.md',ROOT/'native'/role/'input/EXACT_INPUTS.json',ROOT/'native'/role/'input/FAILURE_AND_PERSISTENCE_LIMITS.md']
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file() and '__pycache__' not in p.parts))
with (R/'INITIAL_INPUT_SELECTION.json').open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':paths},f,indent=2);f.write('\n')
print(json.dumps({'files':len(paths)}))
