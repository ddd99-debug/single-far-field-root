from publication import *
import re
tag='FINAL_MATH_005'
assert (ROOT/'results/frozen/MAIN_005/FROZEN_MANIFEST.json').exists()
files=[]
for folder in ['input','results/frozen','results/coordinator']:
 files += [p for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
for name in ['REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','RESUME.md','CONTROL_AND_PROVENANCE.md']:
 p=ROOT/name;assert p.is_file();files.append(p)
# Explicit file-class selection. Never publish native live workspaces or raw private CLI events.
files += [p for p in R.iterdir() if p.is_file() and p.suffix in {'.py','.json'}]
for stage in (R/'dispatches').iterdir():
 if not stage.is_dir():continue
 for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','PUBLIC_EVENTS.jsonl','stderr.log','FALLBACK_STOP.json']:
  p=stage/name
  if p.is_file():files.append(p)
for folder in ['sessions','owned']:
 files += list((R/folder).glob('*.json'))
files += [p for p in (R/'resumption_001').glob('*.json') if p.name not in {'DISPATCH_GATE.json'}]
files += [p for p in D.iterdir() if p.is_file()]
files=sorted(set(files));assert all(p.is_relative_to(ROOT) for p in files)
assert not any(p.name=='events.jsonl' and p.is_relative_to(R/'dispatches') for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
record={'at_utc':now(),'tag':tag,'paths':[p.relative_to(REPO).as_posix() for p in files],'scope':'R008 input, completed frozen proof/review artifacts, visible prompts/public dispatch evidence, original control receipts and exact readback history; no raw private CLI reasoning','same_original_clock':True,'old_results_not_selected':True}
put(R/f'{tag}_SELECTION.json',record)
print(json.dumps({'files':len(files),'bytes':sum(p.stat().st_size for p in files),'tag':tag}))
