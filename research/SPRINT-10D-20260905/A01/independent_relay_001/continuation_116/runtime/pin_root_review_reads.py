from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116');P=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T021')
files=['review_packet001/REVIEW_OBJECT.md','review_packet001/B003.md','review_packet001/A005.md','review_packet001/LEAD002.md',
'review_packet001/SHARED_FAMILY.md','reviews/R1/FIRST_REPORT.md','reviews/R2/FIRST_REPORT.md','reviews/R1/READ_SCOPE.md','reviews/R2/READ_SCOPE.md',
'ERRATA_AND_SCOPE_QUALIFICATION.md','RESULT.md','RESUME.md','ROUTE_SELF_REVIEW.md']
out=A/'runtime/ROOT_REVIEW_READ_PIN001.json';assert not out.exists()
rows=[]
for n in files:
 b=(P/n).read_bytes()
 rows.append({'path':n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'semantic_root_read':'FULL through tool output, not whole dependency audit'})
out.write_text(json.dumps({'observed_after_root_reads_utc':datetime.now(timezone.utc).isoformat(),'files':rows,
'status':'actual current bytes after complete reads; final mutable documents may be revised only with retained snapshots; first reports and packet remain frozen',
'old_numerical_certificates':'REUSED_PREMISES_NOT_REPLAYED','fresh_service':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED'},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'read_pins':len(rows),'proof_verdict_added':False}))
