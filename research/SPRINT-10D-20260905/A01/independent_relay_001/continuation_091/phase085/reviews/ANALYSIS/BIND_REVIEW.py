"""Byte binding for C091 independent analysis review. No numerical research."""
from pathlib import Path
from hashlib import sha256
import json
from datetime import datetime, timezone

out = Path(__file__).resolve().parent
stage = out.parent.parent
workspace = stage.parent.parent
assert stage.name == 'continuation_091'
assert out.name == 'ANALYSIS'
expected = {
    'DRAFT_STATEMENT_V1.md': 'e15187c7d768a8c981a093c83d2307dac65edd76caf0595094f92a7bb9a7e9f3',
    'DRAFT_PROOF_V1.md': '0348a41c6baf7f492c320a46c686a81b6e3fa1741a3b78b4a81a3e0ca8f0baa1',
}
names = [
    'COMMON_INPUT.md', 'USER_ATTACHMENT.md', 'BOUNDARY.json',
    'input/ORIGINAL_PROBLEM.md', 'DRAFT_STATEMENT_V1.md', 'DRAFT_PROOF_V1.md',
    'REVIEW_BINDING_V1.json', 'LEAD_ATTACK.md', 'LEAD_EFFICIENCY_CALCULATION.md',
    'OLD_RESULT_DEDUP.md', 'input/C090/RESULT.md',
    'input/C090/phase084/SUBMITTED_STATEMENT_REQ1.md',
    'input/C090/phase084/SUBMITTED_PROOF_REQ1.md',
    'input/C090/phase084/resp1_structured.json',
    'input/C090/phase084/TERMINAL_RETURN_TEST.md',
    'input/C090/phase084/ERRATA.md',
    'input/C089/phase083/SUBMITTED_STATEMENT_REQ1.md',
    'input/C067/RESULT.md', 'input/C068/RESULT.md',
    'input/C067/phase061/continuation_003/SUBMITTED_STATEMENT_REQ2.md',
    'input/C067/phase061/continuation_003/ERRATA.md',
    'input/C068/phase062/SUBMITTED_STATEMENT.md',
    'input/C068/phase062/SUBMITTED_STATEMENT_REQ2.md',
    'input/C068/phase062/ERRATA.md',
    'input/C068/phase062/FOLLOW_THROUGH_03_ROTATION_CORRECTION.md',
    'tasks/A2/SYMBOLIC_CHECK.py', 'tasks/A2/SYMBOLIC_CHECK.log',
]
records = []
for name in names:
    raw = (stage / name).read_bytes()
    digest = sha256(raw).hexdigest()
    if name in expected:
        assert digest == expected[name], (name, digest)
    records.append({'path': str((stage / name).relative_to(workspace)).replace('\\', '/'),
                    'bytes': len(raw), 'sha256': digest})
original = workspace / 'data/c018_original/C018_NATIVE_LEAD_001.md'
raw = original.read_bytes()
records.append({'path': str(original.relative_to(workspace)).replace('\\', '/'),
                'bytes': len(raw), 'sha256': sha256(raw).hexdigest()})
proof = (stage / 'DRAFT_PROOF_V1.md').read_text(encoding='utf-8')
embedded = {}
for name in ['SUBMITTED_STATEMENT_REQ1.md', 'SUBMITTED_PROOF_REQ1.md']:
    text = (stage / 'input/C090/phase084' / name).read_text(encoding='utf-8').strip()
    count = proof.count(text)
    assert count == 1, (name, count)
    embedded[name] = {'normalized_complete_copy_count': count, 'check': 'PASS'}
data = {'observed_utc': datetime.now(timezone.utc).isoformat(),
        'frozen_hash_checks': 'PASS', 'read_inputs': records,
        'complete_c090_embedding': embedded,
        'native_service_called_by_reviewer': False,
        'backend_identity': 'UNKNOWN'}
(out / 'INPUT_BINDINGS.json').write_text(json.dumps(data, indent=2, ensure_ascii=True)+'\n', encoding='utf-8')
lines = []
for path in sorted(out.iterdir(), key=lambda p: p.name):
    if path.is_file() and path.name != 'CHECKSUMS.sha256':
        lines.append(sha256(path.read_bytes()).hexdigest()+'  '+path.name)
(out / 'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n', encoding='utf-8')
print(json.dumps({'frozen_hash_checks': 'PASS', 'c090_embedding': embedded,
                  'bound_input_count': len(records), 'review_artifact_count': len(lines)}, ensure_ascii=True))
