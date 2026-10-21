from pathlib import Path
import json,hashlib,datetime
from publication import publish,readback
R=Path(__file__).resolve().parents[1];REPO=R.parents[3]
tag='SECOND_CONFLUENCE_002'
assert not (R/'delivery'/f'{tag}_PUBLICATION.json').exists()
proofs=[('MAIN_002','PERSONAL_DERIVATION_002.md'),('C_002','PERSONAL_CONSTRUCTION_002.md'),('P_002','PERSONAL_DERIVATION_002.md'),('R_002','R002/TARGETED_REVIEW_002.md')]
rows=[]
for stage,name in proofs:
 p=R/'results/frozen'/stage/name;b=p.read_bytes()
 rows.append({'path':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'read_scope':'Complete final mathematical body read personally by coordinator; no claim of independent terminal acceptance'})
read=R/'results/COORDINATOR_READING_ADDENDUM_003.json'
assert not read.exists()
read.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'record_is_current_not_historical':True,'files':rows},indent=2)+'\n',encoding='utf-8')
paths=[]
for folder in ['results/frozen','results','input/prompts']:
 it=(R/folder).rglob('*') if folder=='results/frozen' else (R/folder).iterdir()
 paths.extend(p for p in it if p.is_file() and p.suffix not in {'.pyc'})
for stage in ['MAIN_002','P_002','C_002','R_002','MAIN_003','C_003','R_003']:
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EXPORT_SCOPE.json','COMPLETION.json','FINAL.md']:
  p=R/'runtime/dispatches'/stage/name
  if p.is_file():paths.append(p)
for pattern in ['DELIVERY_*.json','MAIN_INPUT_DELIVERY_*.json']:
 paths.extend((R/'runtime').glob(pattern))
for name in ['FIRST_CONFLUENCE_001_REMOTE_READBACK.json','FIRST_CONFLUENCE_001_PUBLICATION.json','FIRST_CONFLUENCE_001_ISOLATION.json']:
 paths.append(R/'delivery'/name)
paths.append(Path(__file__))
ref,changed=publish(tag,[p.relative_to(REPO).as_posix() for p in paths])
receipt=readback(tag,ref,changed)
print(json.dumps({'commit':ref,'files':len(changed),'all_equal':receipt['all_equal']}))
