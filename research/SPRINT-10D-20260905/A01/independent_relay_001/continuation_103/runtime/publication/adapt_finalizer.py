"""Adapt the existing bounded private finalizer/binder, without executing either.

No model, service, Goal, Git, network, or historical-file mutation is made.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
previous = R / 'continuation_101'
rows = []
for source, destination in (
    (previous / 'runtime/publication/finalize_root.py', H / 'finalize_root.py'),
    (previous / 'runtime/audit_actual_service_binding.py', A / 'runtime/audit_actual_service_binding.py'),
):
    assert not destination.exists(), destination
    raw = source.read_bytes()
    text = raw.decode('utf-8')
    # The old finalizer's automatic-next-stage key must point beyond this stage.
    text = text.replace('automatic_C102', 'automatic_C104')
    text = text.replace('31e2f8d81b27c189c7e67a2755442c879aa2b6de',
                        'b599fe11b39db1be34a4dedc92e6807c8d256107')
    text = text.replace('C101', 'C103').replace('c101', 'c103').replace('T006', 'T008')
    destination.write_text(text, encoding='utf-8', newline='\n')
    rows.append({'source': str(source), 'source_sha256': hashlib.sha256(raw).hexdigest(),
                 'destination': str(destination),
                 'destination_sha256': hashlib.sha256(destination.read_bytes()).hexdigest()})
receipt = {'schema': 'c103-existing-finalizer-binder-adaptation-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(), 'files': rows,
    'not_executed': True, 'mathematical_acceptance_not_inferred': True,
    'Git_Goal_model_or_service_requests': 0}
target = H / 'FINALIZER_ADAPTATION.json'
assert not target.exists()
target.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n',
                  encoding='utf-8', newline='\n')
print(json.dumps(receipt, ensure_ascii=False, indent=2))
