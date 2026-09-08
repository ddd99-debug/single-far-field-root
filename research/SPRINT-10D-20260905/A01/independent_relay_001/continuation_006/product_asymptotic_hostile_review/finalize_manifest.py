from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

here=Path(__file__).resolve().parent
inputs=json.loads((here/'INPUT_SNAPSHOTS.json').read_text(encoding='utf-8'))['inputs']
bindings=[]
for item in inputs:
 data=(here/item['snapshot']).read_bytes()
 assert sha256(data).hexdigest()==item['sha256']
 author=Path(item['source']).read_bytes()
 bindings.append({**item,'author_current_sha256':sha256(author).hexdigest(),
                  'author_unchanged_at_finalization':data==author})
files=[]
for path in sorted(here.iterdir()):
 if path.is_file() and path.name!='AUDIT_MANIFEST.json':
  data=path.read_bytes()
  files.append({'file':path.name,'bytes':len(data),'sha256':sha256(data).hexdigest()})
record={
 'recorded_utc':datetime.now(timezone.utc).isoformat(),
 'role':'independent full mathematical review with explicit uniform summation supplement',
 'conclusion':'Exact reduction and carrier asymptotics valid with the supplemental explicit factor and all-index bounds',
 'local_presentation_omissions_identified':1,
 'local_omission_closed_in_supplement':True,
 'full_two_radius_noncancellation_proved':False,
 'slow_reflected_factor_growth_proved':False,
 'original_goal_solved':False,
 'native_submission_by_reviewer':False,
 'numerical_probes_run_by_reviewer':False,
 'input_binding':bindings,
 'files':files,
}
out=here/'AUDIT_MANIFEST.json'
out.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'author_unchanged_count':sum(x['author_unchanged_at_finalization'] for x in bindings),
                  'input_count':len(bindings),
                  'audit_sha256':sha256((here/'AUDIT.md').read_bytes()).hexdigest(),
                  'supplement_sha256':sha256((here/'UNIFORM_SUMMATION_SUPPLEMENT.md').read_bytes()).hexdigest(),
                  'manifest_sha256':sha256(out.read_bytes()).hexdigest()},indent=2))
