from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
required=['REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','TASK_RESULT_MAP.md','CASE_COVERAGE.md','RESUME.md','EXECUTION_ENVIRONMENT.md']
for name in required:assert (ROOT/name).is_file(),name
assert (ROOT/'results/frozen/MAIN_005/FROZEN_MANIFEST.json').is_file()
files=[];raw=[]
for folder in ['results/frozen','results/coordinator','input/prompts','delivery']:
 files.extend((ROOT/folder).rglob('*'))
files.extend(ROOT.glob('*.md'))
files.extend(ROOT.glob('*.json'))
for d in sorted((R/'dispatches').iterdir()):
 if not (d/'DISPATCH.json').is_file():continue
 c=json.loads((d/'COMPLETION.json').read_text(encoding='utf-8'));assert c['exit_code']==0 and c['final_exists'],d.name
 assert (d/'PUBLIC_EVENTS.jsonl').is_file() and (d/'ACTUAL_VISIBLE_PROMPT.md').is_file()
 files.extend(p for p in d.iterdir() if p.name not in {'events.jsonl','stderr.log','LAST_PROGRESS.json'})
 for name in ['events.jsonl','stderr.log']:
  p=d/name;b=p.read_bytes();raw.append({'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'disposition':'preserved locally; separately archived public CLI export; no private session reasoning exported'})
for pattern in ['record_coordinator_reads_*.py','prepare_*checkpoint.py','MAIN_ADJUDICATION_005_*.json','THIRD_CHECKPOINT_*.json']:
 files.extend(R.glob(pattern))
for name in ['prepare_adjudication_005.py','audit_frozen_deliverables.py','audit_final_lifecycle.py','publication.py','GOAL_MIDPOINT_READBACK.json','build_final_inventory.py','write_final_documents.py','bind_final_documents.py','FINAL_DOCUMENT_BINDING.json']:
 p=R/name
 if p.is_file():files.append(p)
files.extend((R/'owned').glob('*.json'));files.extend((R/'sessions').glob('*.json'))
p=ROOT/'native/generation/input/adjudication5/INPUT_BINDING.json';assert p.is_file();files.append(p)
rp=ROOT/'delivery/FINAL_MATH_LOCAL_RAW_INDEX.json'
with rp.open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':raw},f,indent=2);f.write('\n')
files.append(rp)
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file()))
with (R/'FINAL_MATH_SELECTION.json').open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':paths},f,indent=2);f.write('\n')
print(json.dumps({'files':len(paths),'completed_native_stages':len(raw)//2}))
