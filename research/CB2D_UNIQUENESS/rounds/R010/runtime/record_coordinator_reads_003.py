from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
names={
 'B_002':['PERSONAL_DERIVATION_002.md','RESULT_002.md'],
 'C_002':['PERSONAL_DERIVATION_002.md','RESULT_002.md'],
 'MAIN_002':['PERSONAL_CONFLUENCE_002.md','RESULT_002.md'],
 'R1_002':['FIRST_REPORT_002.md','RECONSTRUCTION_002.md','REVIEW_SCOPE_002.json','RESULT.md']}
rows=[]
for stage,files in names.items():
 for name in files:
  p=ROOT/'results/frozen'/stage/name;b=p.read_bytes()
  rows.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_scope':'full text personally read by outer coordinator; reading is not an independent second review'})
assert (ROOT/'results/frozen/R1_002/FIRST_REPORT_002.md').read_bytes()==(ROOT/'reviews/R1_FIRST_002/FIRST_REPORT_002.md').read_bytes()
assert hashlib.sha256((ROOT/'results/frozen/R1_002/RECONSTRUCTION_002.md').read_bytes()).hexdigest()=='671ca98fb5f6a8f4e7ce2d71358eb2747601b703fc9c746893ad6c51e9554809'
p=ROOT/'results/coordinator/READ_LEDGER_003.json'
with p.open('x',encoding='utf-8') as f:
 json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actor':'outer coordinator /root, distinct from original native main','files':rows,'R1_read_binding':'R1 first report and reconstruction were read from the completed mathematical files before final bookkeeping ended; the subsequent completed-stage freeze has the identical first-report bytes and the stated reconstruction hash. No unseen later version is covered.','first_report_immutable_match':True,'mathematical_scope':'A scoped author theorem has positive fresh nonauthor report; native original main adjudication is currently pending. B/C/MAIN diagnostic manuscripts are not independently accepted by this read ledger.'},f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_read_files':len(rows)}))
