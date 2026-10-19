from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parents[1]
paths=[
 'native/generation/results/R012_MAIN/PERSONAL_CONFLUENCE_002.md',
 'native/C/results/R012_C/RECONSTRUCTION_003.md',
 'native/C/results/R012_C/LATE_INPUT_ADDENDUM_003.md',
 'native/C/results/R012_C/KEEP_DROP_003.md',
 'results/COORDINATOR_JOINT_CONTROL_IDENTITY_002.md',
]
rows=[]
for rel in paths:
 p=R/rel;b=p.read_bytes();rows.append({'path':rel,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read':'complete proof text actually returned and read; live file hash, later frozen equality must be checked'})
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reads':rows,'truncation_repair':'Combined C output was truncated; RECONSTRUCTION lines 251-end plus LATE_INPUT first 15 lines were subsequently fully returned. Together the visible returns cover all three C texts. No initial truncated output alone is called a complete read.','scope':'Outer coordinator reading and mathematical checks, not a fresh nonauthor full-branch reconstruction. MAIN002 and C003 still in flight at read time.'}
with (R/'runtime/COORDINATOR_READ_RECEIPT_004.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'files_read':len(rows),'status':'live hashes recorded; no completion inferred'}))
