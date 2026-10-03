from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

stage = Path(__file__).resolve().parents[1]
native = Path(json.loads((stage / 'BOUNDARY.json').read_bytes())['native_workspace'])
source = stage / 'ROOT_ANALYTIC_BRANCH_SCOPE_TEST_004.md'
target = native / 'data/c018_topology/T010.refs' / source.name
raw = source.read_bytes()
assert not target.exists()
target.write_bytes(raw)
control = stage / 'runtime/native_execution_001/control/STEER005_ANALYTIC_SCOPE.json'
assert not control.exists()
request = {'method': 'turn/steer', 'params': {
    'threadId': '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',
    'expectedTurnId': '01a10231-53ad-71b0-8713-cec6adc807c3',
    'input': [{'type': 'text', 'text':
        'Root checked A stronger proof and C raw operator against old exact-width '
        'propagation, corrected normal estimate, whole inverse and complex-Q '
        'proof. New refs/ROOT_ANALYTIC_BRANCH_SCOPE_TEST_004.md records the exact '
        'normalized shift/multiplier/paired flux checks and separate source '
        'integrability obligation. No independent acceptance. If the analytic '
        'upgrade closes, the primary arc avoids the unresolved simple root. '
        'Please still analyze an actual positive-t branch state and its core '
        'and protected nonlinear margin before closeout; within-old-SECTION '
        'local steps may close G1 but are not G2, and c_sec=0 leaves (1-t)q0.'}]}}
control.write_text(json.dumps(request, ensure_ascii=False, indent=2) + '\n',
                   encoding='utf-8', newline='\n')
receipt = stage / 'runtime/ROOT_SCOPE_INPUT_BINDING_005.json'
assert not receipt.exists()
receipt.write_text(json.dumps({'at_utc': datetime.now(timezone.utc).isoformat(),
    'source': str(source), 'native_copy': str(target),
    'sha256': hashlib.sha256(raw).hexdigest(), 'byte_equal': target.read_bytes() == raw,
    'steer_request': str(control), 'new_model_request': False}, indent=2) + '\n',
    encoding='utf-8', newline='\n')
print(json.dumps({'staged_note': source.name, 'same_turn_steer_written': True}))
