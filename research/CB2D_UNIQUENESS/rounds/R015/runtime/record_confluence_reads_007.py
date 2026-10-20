from pathlib import Path
import hashlib,json,datetime
root=Path(__file__).resolve().parents[1]
target=root/'runtime/COORDINATOR_READ_ADDENDUM_007.json'
assert not target.exists()
spec=[('results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md','Full immutable mathematical body read in the earlier contiguous context of this same round before 20:42:41Z; sections 1--3 reread after compaction. No new review date fabricated.'),('results/frozen/R_004/TARGETED_REVIEW_004.md','Entire immutable final proof read in two untruncated blocks after final freeze.'),('results/frozen/R_004/LATE_INPUT_RECONSTRUCTION_004.md','Entire immutable late-source reconstruction read after final freeze.')]
rows=[]
for name,scope in spec:
 p=root/name;b=p.read_bytes();rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_scope':scope})
data={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator','files':rows,'scope':'Mathematical synthesis, not a new independent review or numerical replay. R004 prospectively resolved its initial missing-source limitation through actual late reads; preserve FIRST_REPORT_004 and failed replay. MAIN003 new connection is being checked separately in R005.','current_open_arrow':'A genuine original-source positive obstruction or physically realized exact zero; source criterion alone does not provide either.'}
target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'at_utc':data['at_utc']}))
