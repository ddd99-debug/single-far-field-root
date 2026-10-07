"""Correct only current uncommitted C111 archive labels; preserve first bytes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
hold = H / 'scope_correction001'
assert not hold.exists()
hold.mkdir()
rows = []
for name in ('c111_contract.py', 'curate_stage.py', 'publish_stage.py'):
    f = H / name
    before = f.read_bytes()
    count = before.count(b'continuation_110')
    assert count > 0, name
    after = before.replace(b'continuation_110', b'continuation_111')
    (hold / name).write_bytes(before)
    f.write_bytes(after)
    rows.append({'name': name, 'literal_labels_corrected': count,
                 'before_sha256': hashlib.sha256(before).hexdigest(),
                 'after_sha256': hashlib.sha256(after).hexdigest()})
# Record rather than rerun or rewrite the original adaptation receipt.
rec = {'schema': 'c111-uncommitted-scope-label-correction-v1',
       'utc': datetime.now(timezone.utc).isoformat(), 'files': rows,
       'reason': 'Initial literal adaptation retained continuation_110 labels; all current publication scope is continuation_111.',
       'initial_helper_adaptation_receipt_preserved': True,
       'old_source_or_math_changed': False, 'Git_or_remote_mutations': False,
       'policy_or_privacy_guards_changed': False}
(H / 'HELPER_SCOPE_CORRECTION_001.json').write_text(json.dumps(rec, indent=2)+'\n', encoding='utf-8', newline='\n')
print(json.dumps(rec))
