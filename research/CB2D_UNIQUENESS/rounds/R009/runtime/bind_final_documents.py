from pathlib import Path
import json,hashlib,datetime,re
ROOT=Path(__file__).resolve().parents[1]
names=['REPORT.md','PROOF_INVENTORY.md','PROOF_INVENTORY.json','REVIEW_SCOPE.md','DEPENDENCIES.md','TASK_RESULT_MAP.md','CASE_COVERAGE.md','RESUME.md','EXECUTION_ENVIRONMENT.md']
rows=[];links=[]
for name in names:
 p=ROOT/name;b=p.read_bytes();rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
 if p.suffix=='.md':
  for link in re.findall(r'\]\(([^)]+)\)',b.decode('utf-8')):
   if '://' in link or link.startswith('#'):continue
   exists=(p.parent/link).is_file();pending=link=='CONTROL_CLOSEOUT.md'
   assert exists or pending,(name,link)
   links.append({'document':name,'target':link,'exists':exists,'pending_control_receipt_document':pending and not exists})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'links':links,'interpretation':'Editorial/fixed-byte binding only; not independent mathematical acceptance. Control closeout is written only after actual pause/readback.'}
with (ROOT/'runtime/FINAL_DOCUMENT_BINDING.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'bound_documents':len(rows),'links_checked':len(links),'only_pending_target':'CONTROL_CLOSEOUT.md'}))
