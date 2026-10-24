"""Freeze local author artifacts without publication or mathematical verification."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

W=Path(__file__).resolve().parents[2]
O=W/'results/W1'
R=W/'results/staged_002'
now=datetime.now(timezone.utc).isoformat()
descriptions={
 'input/TASK.md':'finite corrective W1 objective, actual derivation required, no global archive gate',
 'input/READING_AMENDMENT.md':'personal/direct source reading with exact accepted interface consumption; coverage separate from acceptance',
 'input/EXECUTION_CONTRACT.md':'finite author/review/role limits, one joint initial selection, protected objects and stopping',
 'input/MATHEMATICAL_TARGET.md':'exact A/B/C program, macro optical constants, positive n/h occupancy, full Y+ and new-state consumer prices',
 'input/SOURCE_LOCK.json':'immutable source commit, core hashes/actual run bindings, six interfaces and old/new state separation',
 'read_staged.py':'checked bounded chunk reader; delivery is not personal reading',
 'input/ACTUAL_DISPATCH_STAGED_002.md':'current finite author prompt restatement, no further model roles/search/verification or publication'}
path=R/'LOCAL_READ_RECEIPTS.jsonl'
seen=set()
if path.exists():
    seen={json.loads(x)['path'] for x in path.read_text(encoding='utf-8').splitlines() if x.strip()}
with path.open('a',encoding='utf-8',newline='\n') as f:
    for name,summary in descriptions.items():
        data=(W/name).read_bytes()
        rec={'at':now,'path':name,'sha256':hashlib.sha256(data).hexdigest(),
             'bytes':len(data),'lines':len(data.decode('utf-8').splitlines()),
             'classification':'PERSONAL_FULL_READ','summary':summary,
             'summary_detail':'results/staged_002/CORE_READ_SUMMARIES.md'}
        if name not in seen:
            f.write(json.dumps(rec,ensure_ascii=False)+'\n')
    if 'data/W1.md' not in seen:
        b=(W/'data/W1.md').read_bytes()
        assert b==(W/'input/MATHEMATICAL_TARGET.md').read_bytes()
        f.write(json.dumps({'at':now,'path':'data/W1.md','sha256':hashlib.sha256(b).hexdigest(),
            'classification':'EXACT_BYTE_IDENTITY_TO_PERSONALLY_FULL_READ_INPUT',
            'base':'input/MATHEMATICAL_TARGET.md','complete_statement_preserved':True})+'\n')

required=['STATEMENT.md','PROOF.md','PARAMETER_WINDOW.md','STATE_ID_MAP.md','DEPENDENCIES.json',
 'READ_SCOPE.md','FIRST_GAP.md','AUTHOR_RESULT.md','ORIGINAL_DRAFT.md','CORRECTIONS.md',
 'RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','blueprint.md']
for name in required:
    assert (O/name).is_file() and (O/name).stat().st_size>0
assert not (O/'blueprint_verified.md').exists()
deps=json.loads((O/'DEPENDENCIES.json').read_text(encoding='utf-8'))
pending=[d['fact_id'] for d in deps['dependencies'] if d['historical_run_binding_status']=='PENDING_COORDINATOR_BINDING']
assert len(pending)==6
report={'frozen_at':now,'artifact_status':'AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW',
 'terminal_verdict':'CHECKPOINT','all_required_artifacts_present':True,
 'independent_verification':'NOT_RUN','verified_blueprint_absent':True,
 'pending_historical_run_bindings':pending,
 'publication':'NOT_RUN_COORDINATOR_ONLY','joint_initial_selections':1,
 'checksums_scope':'all files under results/W1 and results/staged_002, excluding CHECKSUMS.sha256 itself',
 'not_a_numerical_geometry_certificate':True}
(O/'validation/FREEZE_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
files=sorted([p for root in (O,R) for p in root.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256'],key=lambda p:str(p))
lines=[]
for p in files:
    lines.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(W).as_posix())
manifest='\n'.join(lines)+'\n'
(O/'CHECKSUMS.sha256').write_text(manifest,encoding='ascii')
for line in lines:
    h,name=line.split('  ',1)
    assert hashlib.sha256((W/name).read_bytes()).hexdigest()==h
print(json.dumps({'files_hashed_and_readback_checked':len(lines),
 'PROOF_sha256':hashlib.sha256((O/'PROOF.md').read_bytes()).hexdigest(),
 'manifest_sha256':hashlib.sha256(manifest.encode('ascii')).hexdigest(),
 'all_required_files':True,'pending_bindings':pending,'terminal_verdict':'CHECKPOINT'},indent=2))
