"""Archive the two completed bands and stable work; exclude live numerical streams."""
from pathlib import Path
from datetime import datetime,timezone
import json
A=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[1]));P=A/'publication';O=A/'native/generation/results/c158'
items={x['logical']:x for x in json.loads((P/'PUBLISH_SELECTION.json').read_bytes())['files']}
def add(p,logical):
    assert p.is_file(),p
    items[logical]=dict(source=p.relative_to(A).as_posix(),logical=logical)
for p in O.iterdir():
    if p.is_file() and p.suffix in ('.md','.json','.mmd','.sha256'):add(p,'math/'+p.name)
for sub in ('families_008','families_009','families_010','families_011'):
    for p in (O/sub).iterdir():
        if p.is_file():add(p,'math/'+sub+'/'+p.name)
for p in (O/'certificate_013').iterdir():
    if not p.is_file():continue
    if p.name.startswith('SURFACE_RUN_'):
        key=p.stem.removeprefix('SURFACE_RUN_')
        if not (O/'certificate_013'/f'SURFACE_NODES_{key}.json').exists():continue
    if p.name.startswith('POINT_RUN_'):
        key=p.stem.removeprefix('POINT_RUN_')
        if not (O/'certificate_013'/f'POINT_CERTIFICATE_{key}.json').exists():continue
    add(p,'math/certificate_013/'+p.name)
for p in (O/'scripts').glob('*.py'):add(p,'math/scripts/'+p.name)
for p in (O/'logs').glob('*.log'):
    if p.name.startswith('surfaces_lane_'):continue
    add(p,'math/logs/'+p.name)
for p in (A/'prompts').glob('*.md'):add(p,'prompts/'+p.name)
for p in (A/'runtime/controller002').glob('COMMAND_RETURN_*.json'):add(p,'runtime/controller002/'+p.name)
for n in ('GOAL_READ_010_goal_state_readback.json','LATEST_QUOTA.json','LIVE_STATUS.json'):
    add(A/'runtime/controller002'/n,'runtime/controller002/'+n)
for n in ('PRE_REVIEW_OBLIGATIONS_017.md','prepare_native_runner_016.py','prepare_review_dependencies_018.py','prepare_review_dependencies_019.py','prepare_native_runner_020.py','check_closed_union_021.py','CLOSED_UNION_AUDIT_021.json'):
    add(A/'coordinator'/n,'coordinator/'+n)
for n in ('process_identity_016.py','native_review_owned_001.py','native_review_owned_002.py'):
    add(A/'runtime'/n,'runtime/'+n)
for n in ('CARRIED_DEPENDENCY_COPY_019.json','RUNNER_ADAPTATION_016.json','RUNNER_BINDING_REVISION_020.json'):
    add(A/'runtime/verifier_gate'/n,'runtime/verifier_gate/'+n)
for n in ('PUBLISHED.json','REMOTE_READBACK.json'):
    add(P/'snapshots/physical_checkpoint_015'/n,'publication/prior_physical_checkpoint_015/'+n)
add(P/'prepare_selection_022.py','publication/prepare_selection_022.py')
ledger=json.loads((O/'COVERAGE_LEDGER.json').read_bytes())
sel=dict(at=datetime.now(timezone.utc).isoformat(),mathematical_status='CHECKPOINT_ACTIVE: completed first two broad physical bands; source-specific continuous certificates in production; full A158 and independent acceptance pending',coverage_status_counts=ledger['coverage_status_counts'],files=list(items.values()))
(P/'PUBLISH_SELECTION.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(logical_files=len(items),coverage=sel['coverage_status_counts'],native_requests=0)))
