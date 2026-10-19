from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]; REPO=ROOT.parents[3]
items=[
 ('results/frozen/A_002/PERSONAL_DERIVATION_002.md','full mathematical body read before context compaction; immutable frozen copy'),
 ('results/frozen/B_002/PERSONAL_DERIVATION_002.md','full final frozen text read 2026-10-19 after compaction, including final scope qualifications'),
 ('results/frozen/C_REVIEW_002/FIRST_REPORT_002.md','full first report read before compaction; preserve immutable first wording'),
 ('results/frozen/C_REVIEW_002/FIRST_REPORT_SCOPE_NOTE_002.md','full separate reviewer correction read before compaction; does not overwrite first report'),
 ('results/frozen/C_REVIEW_002/PERSONAL_DERIVATION_002.md','full reconstruction read before compaction; reviewer additions are not independently reviewed'),
 ('results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md','full initial 18457-byte mathematical body and later appended section read before compaction; final frozen body 19638 bytes'),
 ('results/frozen/MAIN_002/CONFLUENCE_002.md','full initial body plus later appended section read before compaction'),
 ('results/frozen/MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md','full final frozen text reread after compaction, including complete Fourier and remainder estimates'),
 ('results/frozen/MAIN_002/RESULT_002.md','full final result read after actual completion; result is not a substitute for proof bodies')]
rows=[]
for rel,scope in items:
 p=ROOT/rel;b=p.read_bytes();rows.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_scope':scope})
for name in ['M_CURVED_REFLECTION_DEFECT_003.md','M_FAILED_PHYSICAL_JET_TRANSFER_004.md']:
 p=REPO/'research/CB2D_UNIQUENESS/rounds/R004/results/math'/name;b=p.read_bytes()
 rows.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_scope':'full visible-text old-source read before compaction; exact baseline match separately checked by third-stage preparation; no new acceptance'})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','scope':'Actual reads across this continuing R009 turn; not historical R001-R008 reconstruction; not an independent audit certificate. Split reads stated explicitly.','files':rows}
p=ROOT/'results/coordinator/READ_LEDGER_005.json'
with p.open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'files':len(rows)}))
