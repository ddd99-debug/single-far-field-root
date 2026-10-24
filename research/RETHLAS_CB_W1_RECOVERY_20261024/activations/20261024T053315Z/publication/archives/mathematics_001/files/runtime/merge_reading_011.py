from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]
OLD=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
sha=lambda b:hashlib.sha256(b).hexdigest();now=lambda:datetime.now(timezone.utc).isoformat()
def loadl(p):return [json.loads(s) for s in p.read_text(encoding='utf8').splitlines() if s.strip()]
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
U={x['sha256']:x for x in json.loads((OLD/'reading/UNIQUE_CONTENT_INITIAL.json').read_bytes())}
old=loadl(OLD/'reading/READ_RECEIPTS.jsonl'); oldsha={r['canonical_content_id'] for r in old};assert len(oldsha)==23
files=[A/'reading/ROOT_NEW_RESPONSE_READ_RECEIPTS.jsonl',A/'native/author_001/results/staged_002/READ_RECEIPTS.jsonl',A/'native/history_001/results/staged_002/READ_RECEIPTS.jsonl']
hist2=A/'native/history_002/results/staged_002/READ_RECEIPTS.jsonl'
if hist2.exists():files.append(hist2)
valid={};partials=[];allrows=[]
for p in files:
 for r in loadl(p):
  h=r.get('sha256',r.get('canonical_content_id'));assert h in U
  cov=r.get('coverage',{})
  structured_full=isinstance(cov,dict) and cov.get('status')=='FULL_FILE_READ' and cov.get('eof_observed') is True and not cov.get('gaps')
  full=(r.get('eof_fully_covered') is True or r.get('eof') is True or structured_full) and r.get('classification')!='PARTIAL_ORIGINAL'
  # Never infer a personal receipt from a delivered interval or tool return alone.
  personal=r.get('personally_read_and_understood') is True or bool(r.get('personal_reading_attestation')) or (bool(r.get('personal_intervals')) and all(x.get('personally_consumed') is True for x in r['personal_intervals']))
  if full and personal:
   x={'source_commit':'4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f','canonical_content_id':h,'bytes':U[h]['bytes'],'logical_paths':U[h]['logical_paths'],'representative':U[h]['representative'],'actual_receipt_file':p.relative_to(A).as_posix(),'receipt':r,'is_new_unique':h not in oldsha}
   allrows.append(x);valid.setdefault(h,x)
  else:partials.append({'source':p.relative_to(A).as_posix(),'sha256':h,'receipt':r,'counted_full':False})
new=[valid[h] for h in sorted(valid.keys()-oldsha)]
covered=oldsha|set(valid);remaining=set(U)-covered
(A/'reading/NEW_UNIQUE_FULL_READ_RECEIPTS.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in new),encoding='utf8')
save(A/'reading/PERSONAL_RECEIPT_LINKS.json',allrows)
save(A/'reading/PARTIAL_READ_CURSORS.json',partials)
save(A/'reading/REMAINING_CURSOR_DELTA.json',{'at':now(),'immutable_base_commit':'137322ff935e40306dcc131da9c4b03d83ed428c','base_remaining_path':'research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z/publication/archives/mathematics_001/files/reading/REMAINING_UNIQUE_CONTENT.json','base_remaining_sha256':sha((OLD/'reading/REMAINING_UNIQUE_CONTENT.json').read_bytes()),'remove_fully_read_unique_ids':[x['canonical_content_id'] for x in new],'partially_read_file':'reading/PARTIAL_READ_CURSORS.json','reconstruction':'Inherited remaining list minus these exact SHA identities, with partial cursors attached. Every other item remains; no keyword-based or title-based exclusion.','remaining_unique_all_content':len(remaining),'mathematical_total':'UNKNOWN_UNCLASSIFIED_REMAINDER','classification':'not all remaining objects are mathematical proofs','priority_next':['Remaining direct-dependency full content, exact versions and source-return differences','Other 3D accepted/rejected/unfinished mathematical contents','Remaining 3D and 2D mathematical contents (reading only)','Unique mathematical public-log sections and code/certificates; unclassified records remain']})
status={'at':now(),'HISTORY_READ_COVERAGE':'IN_PROGRESS','W1_DEPENDENCIES_READY':True,'direct_dependency_read_scope':'Full ac6/a29 plus exact named predecessor statements and used proof interfaces, actual historical returns bound; not universal ancestry reproof','inherited_full_read_unique':23,'new_full_read_unique':len(new),'total_full_read_unique':len(covered),'new_unique_bytes':sum(x['bytes'] for x in new),'total_full_read_unique_bytes':sum(U[h]['bytes'] for h in covered),'full_read_logical_aliases':sum(len(U[h]['logical_paths']) for h in covered),'all_content_unique_count':len(U),'remaining_unread_or_partial_or_unclassified_unique':len(remaining),'mathematical_total':'UNKNOWN','knowledge_percentage':'NOT_DEFINED','new_full_read_receipt_sha256':sha((A/'reading/NEW_UNIQUE_FULL_READ_RECEIPTS.jsonl').read_bytes()),'history_batch002_returned':(A/'runtime/history_002/CLOSE.json').exists(),'all_archive_complete':False}
save(A/'reading/READING_STATUS.json',status)
print(json.dumps(status,ensure_ascii=False))
