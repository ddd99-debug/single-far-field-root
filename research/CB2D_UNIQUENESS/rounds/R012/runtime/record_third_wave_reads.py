from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parents[1]
rows=[]
for name in ['FIRST_REPORT_004.md','RECONSTRUCTION_004.md']:
 p=R/'native/C/results/R012_C'/name;b=p.read_bytes();rows.append({'path':p.relative_to(R).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'reading':'complete actual text; reconstruction returned in consecutive lines 1-270 and 271-end, without omitted output'})
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'phase':'C004 still writing metadata; no completed stage or final unchanged bytes inferred','mathematical_checks':'Outer coordinator checked the global L2 potential class, full weak conormal pairings, distributional interface source sign (C24), derivative Green signs, and explicit conjugated control (C33). This is coordinator author adjudication, not a new fresh full-branch nonauthor review.'}
with (R/'runtime/COORDINATOR_READ_RECEIPT_006.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'proofs_fully_read':len(rows),'final_freeze_check_required':True}))
