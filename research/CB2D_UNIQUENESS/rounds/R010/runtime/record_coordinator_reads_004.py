from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[3]
items=[
 ('research/CB2D_UNIQUENESS/rounds/R010/TASK.md','full instruction reread; no new activation'),
 ('research/CB2D_UNIQUENESS/rounds/R010/REVIEW_AND_SOURCES.md','full input reread; source/task scope, not independent acceptance'),
 ('research/CB2D_UNIQUENESS/rounds/R010/results/frozen/R1_002/REVIEW_SCOPE_002.json','full exact review scope'),
 ('research/CB2D_UNIQUENESS/rounds/R010/results/frozen/MAIN_002/DEPENDENCIES_002.md','full dependency and reading boundary'),
 ('research/CB2D_UNIQUENESS/rounds/R009/REVIEW_SCOPE.md','full inherited review scope; not whole old proof rereview'),
 ('research/CB2D_UNIQUENESS/rounds/R009/REPORT_SCOPE_NOTE_001.md','full original correction retained'),
 ('research/CB2D_UNIQUENESS/rounds/R008/REVIEW_SCOPE.md','full inherited exact scope only'),
 ('research/CB2D_UNIQUENESS/rounds/R007/REVIEW_SCOPE.md','full inherited exact scope only'),
 ('research/CB2D_UNIQUENESS/rounds/R005/results/RESULT.md','full result; not new proof reconstruction'),
 ('research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R1/RESULT.md','full review summary; not full first-report reconstruction'),
 ('research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/R2/RESULT.md','full review summary; not full first-report reconstruction'),
]
rows=[]
for rel,scope in items:
 b=(REPO/rel).read_bytes();rows.append({'path':rel,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'scope':scope,'reading_basis':'actual complete Get-Content output read in this root turn before ledger creation'})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','files':rows,'missing_lookup_retained':{'path':'research/CB2D_UNIQUENESS/rounds/R005/REVIEW_SCOPE.md','result':'path does not exist; rg found actual results and scoped review summaries; no replacement historical file created'},'whole_old_proofs_newly_reaccepted':False}
with (ROOT/'results/coordinator/READ_LEDGER_004.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'files':len(rows),'whole_old_proofs_newly_reaccepted':False}))
