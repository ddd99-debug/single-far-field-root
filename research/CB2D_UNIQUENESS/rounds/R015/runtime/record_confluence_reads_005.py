from pathlib import Path
import hashlib,json,datetime
root=Path(__file__).resolve().parents[1]
target=root/'runtime/COORDINATOR_READ_ADDENDUM_005.json'
assert not target.exists()
files=['results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md','results/frozen/R_003/TARGETED_REVIEW_003.md','results/frozen/C_003/PERSONAL_CONSTRUCTION_003.md']
rows=[]
for name in files:
 p=root/name;b=p.read_bytes();rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_scope':'full immutable proof body'})
preserved=[]
for earlier,later in [('C_001','C_003'),('R_001','R_003'),('R_002','R_003'),('MAIN_001','MAIN_002')]:
 a=root/'results/frozen'/earlier;b=root/'results/frozen'/later
 manifest=json.loads((a/'FROZEN_MANIFEST.json').read_text(encoding='utf-8'))
 mismatch=[]
 for row in manifest['files']:
  p=b/row['path']
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:mismatch.append(row['path'])
 preserved.append({'earlier':earlier,'later':later,'files_compared':len(manifest['files']),'mismatches':mismatch})
data={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator','files':rows,'live_C003_read_not_used_as_final_binding':'Live proof read was followed by complete immutable reread after C corrected the phase input; only frozen hash above is carrying.','scope':'Coordinator mathematical reading; no new independent review or numerical replay claim. R003 reviews only coordinator weaker band proof, not MAIN002 stronger estimate or compactness floor. C003 numerical chain is author-only.','prior_frozen_stage_preservation_comparison':preserved}
target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(data))
