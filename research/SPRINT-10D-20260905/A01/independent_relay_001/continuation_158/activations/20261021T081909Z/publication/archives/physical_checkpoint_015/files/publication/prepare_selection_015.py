"""Incremental checkpoint selection, excluding live numerical streams."""
from pathlib import Path
import json
A=Path(__file__).resolve().parents[1];P=A/'publication';O=A/'native/generation/results/c158'
items={x['logical']:x for x in json.loads((P/'PUBLISH_SELECTION.json').read_bytes())['files']}
def add(p,logical):
    assert p.is_file(),p
    items[logical]=dict(source=p.relative_to(A).as_posix(),logical=logical)
for p in (A/'prompts').glob('*.md'):add(p,'prompts/'+p.name)
for n in ('FREQUENCY_UNION_012.md','prepare_native_gate_013.py','read_progress_014.py','CHECKPOINT_015.md'):
    add(A/'coordinator'/n,'coordinator/'+n)
for n in ('CONTINUOUS_CERTIFICATE_PROOF_006.md','COVERAGE_LEDGER_008.json'):
    add(O/n,'math/'+n)
for p in (O/'certificate_006').iterdir():
    if p.is_file():add(p,'math/certificate_006/'+p.name)
for n in ('assemble_008.py',):add(O/'scripts'/n,'math/scripts/'+n)
for p in (A/'runtime/controller002').glob('COMMAND_RETURN_*.json'):add(p,'runtime/controller002/'+p.name)
for n in ('LATEST_QUOTA.json','LIVE_STATUS.json'):add(A/'runtime/controller002'/n,'runtime/controller002/'+n)
for n in ('PUBLICATION_TRANSPORT_FAILURE_011.json','recover_publication_011.py','prepare_selection_015.py'):
    add(P/n,'publication/'+n)
for n in ('PUBLISHED.json','REMOTE_READBACK.json','BLOB_RECOVERY_011.json'):
    add(P/'snapshots/mathematical_checkpoint_010'/n,'publication/prior_mathematical_checkpoint_010/'+n)
for n in ('FINAL_BUILDER_CAPABILITY_GATE.json','FINAL_BUILDER_CAPABILITY_GATE_PROBE_EXIT.json','EXACT_BUILDER_BINDING.json','ADAPTATION.json','NATIVE_IMPLEMENTATION_BINDING.json'):
    add(A/'runtime/verifier_gate'/n,'runtime/verifier_gate/'+n)
sel=dict(mathematical_status='CHECKPOINT_ACTIVE: first author continuous physical strip certified under explicit arithmetic premises; 541 whole original leaves still unpaid; no C158 independent acceptance',files=list(items.values()))
(P/'PUBLISH_SELECTION.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(logical_files=len(items),A158='UNRESOLVED',native_acceptance=False)))
