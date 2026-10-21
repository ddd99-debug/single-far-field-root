"""Additive complete-author publication while the sole independent review runs."""
from pathlib import Path
from datetime import datetime,timezone
import json
def lp(p):
 s=str(Path(p).absolute());return Path(s if s.startswith('\\\\?\\') else '\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);P=A/'publication';O=A/'native/generation/results/c158'
items={x['logical']:x for x in json.loads((P/'PUBLISH_SELECTION.json').read_bytes())['files']}
def add(p,n):
 assert p.is_file(),str(p);items[n]=dict(source=p.relative_to(A).as_posix(),logical=n)
for p in O.rglob('*'):
 if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc':continue
 rel=p.relative_to(O)
 if any(t.startswith('FINAL_PACKET_') for t in rel.parts):continue
 add(p,'math/'+rel.as_posix())
for p in (O/'FINAL_PACKET_070').iterdir():
 if p.is_file():add(p,'math/author_packet_070/'+p.name)
for p in (A/'prompts').glob('*.md'):add(p,'prompts/'+p.name)
for n in ('freeze_native_packet_031.py','PACKET_FREEZER_REVISION_031.json','RECTANGLE_COVER_SIMPLIFICATION_030.md',
          'CLOSED_UNION_AUDIT_032.json','settle_author_033.py','AUTHOR_SETTLED_033.json',
          'repair_native_environment_034.py','NATIVE_ENVIRONMENT_REPAIR_034.json'):
 add(A/'coordinator'/n,'coordinator/'+n)
for p in (A/'coordinator/review_packet_001').iterdir():
 if p.is_file():add(p,'coordinator/review_packet_001/'+p.name)
for n in ('ROLE_REGISTRY.json','native_review_owned_003.py'):
 add(A/'runtime'/n,'runtime/'+n)
for n in ('EXIT.json','OWNED_INTERRUPT_RETURN.json','COORDINATOR_STOP.json','BEFORE_CLOSE_GOAL.json',
          'TURN_EVENTS.jsonl','PUBLIC_MESSAGES.jsonl','LATEST_QUOTA.json'):
 add(A/'runtime/controller002'/n,'runtime/controller002/'+n)
for n in ('ACTUAL_NATIVE_ARGV.json','ACTUAL_FINAL_NATIVE_CAPABILITY.json','ACTUAL_FINAL_NATIVE_CAPABILITY_PROBE_EXIT.json'):
 add(A/'runtime/verifier_gate'/n,'runtime/verifier_gate/'+n)
for n in ('STARTED.json','TOOL_FAILURE.json'):add(A/'runtime/native_review001'/n,'runtime/native_review001/'+n)
for n in ('STARTED.json','ACTUAL_REQUEST.json'):add(A/'runtime/native_review002'/n,'runtime/native_review002/'+n)
for n in ('PUBLISHED.json','REMOTE_READBACK.json'):
 add(P/'snapshots/four_band_checkpoint_029'/n,'publication/prior_four_band_checkpoint_029/'+n)
add(P/'prepare_selection_035.py','publication/prepare_selection_035.py')
ledger=json.loads((O/'COVERAGE_LEDGER_068.json').read_bytes())
assert ledger['author_all_leaf_certificates_complete'] and ledger['counts']['C158_AUTHOR_CERTIFICATE_UNION']==541
sel=dict(at=datetime.now(timezone.utc).isoformat(),
 mathematical_status='COMPLETE AUTHOR A158 candidate: six physical bands and all original 1122 leaves covered; sole independent native review 20261021T103704Z_99a561aecdbb in flight; no independent acceptance yet',
 verdict='CHECKPOINT',files=list(items.values()))
(P/'PUBLISH_SELECTION.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(logical_files=len(items),author_complete=True,independent_acceptance=False)))
