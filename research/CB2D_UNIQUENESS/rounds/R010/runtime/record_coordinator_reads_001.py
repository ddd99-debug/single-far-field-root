from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
paths=['research/CB2D_UNIQUENESS/PROBLEM.md']
paths+=['research/CB2D_UNIQUENESS/rounds/R001/results/'+p for p in ['DEPENDENCIES.md','math/C/ACTIVE_FILLED_CELLS.md','math/ROOT_TWO_PHASE_CONTACT_001.md','math/ROOT_ERRATA_001.md','reviews/ROOT_ADJUDICATION.md','math/B/BOUNDARY_JET_PROOF_001.md','math/C/STREAM_VORTEX_PROPOSITION.md','math/C/EXPOSED_GEOMETRY_DRAFT.md','math/C/BOUNDARY_ORDER_AND_TRANSFER.md','reviews/pde_review/FIRST_REPORT.md','reviews/physics_review/FIRST_REPORT.md']]
paths+=['research/CB2D_UNIQUENESS/rounds/R009/'+p for p in ['REPORT.md','REPORT_SCOPE_NOTE_001.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md']]
paths+=['research/CB2D_UNIQUENESS/rounds/R010/'+p for p in ['TASK.md','REVIEW_AND_SOURCES.md','MANIFEST.json']]
rows=[{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_scope':'full text personally read by coordinator in this R010 turn'} for p in paths for b in [(REPO/p).read_bytes()]]
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actor':'outer coordinator /root, distinct from native original main','files':rows,'truncation_handling':'Initial aggregated B finite-order display and first-report display were truncated; B opening 0-1 reread, and each entire first report reread separately before marking full. Hashing alone is not reading.','review_scope':'Reading old proofs does not constitute a new independent acceptance; original audit bounds preserved.'}
p=ROOT/'results/coordinator/READ_LEDGER_001.json';p.parent.mkdir(parents=True,exist_ok=True)
with p.open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_read_files':len(rows),'path':str(p)}))
