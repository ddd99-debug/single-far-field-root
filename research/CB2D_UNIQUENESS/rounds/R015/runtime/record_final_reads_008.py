from pathlib import Path
import hashlib,json,datetime
root=Path(__file__).resolve().parents[1];target=root/'runtime/COORDINATOR_READ_ADDENDUM_008.json'
assert not target.exists()
names=['results/frozen/MAIN_004/PERSONAL_CONFLUENCE_004.md','results/frozen/R_005/TARGETED_REVIEW_005.md']
rows=[]
for name in names:
 p=root/name;b=p.read_bytes();rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_scope':'Entire final immutable proof read in one untruncated tool response, with direct sign/domain/scope checking.'})
preserved=[]
for old,new in [('MAIN_003','MAIN_004'),('R_004','R_005')]:
 manifest=json.loads((root/'results/frozen'/old/'FROZEN_MANIFEST.json').read_text(encoding='utf-8'));bad=[]
 for entry in manifest['files']:
  p=root/'results/frozen'/new/entry['path']
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:bad.append(entry['path'])
 preserved.append({'earlier':old,'later':new,'files':len(manifest['files']),'mismatches':bad});assert not bad
data={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator','files':rows,'scope':'Final mathematical synthesis. MAIN004 remains author-only; R005 is a participating nonauthor check only of MAIN003. No fresh terminal rebuild, new computational replay, service verification or Lean claim.','preservation':preserved,'decision_basis':'Adopt main bounded mathematical freeze after the executed different routes and actual nonleading challenges; the joint real-shape feasibility remains open.'}
target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps({'final_proofs_read':len(rows),'preservation_all_equal':True,'at_utc':data['at_utc']}))
