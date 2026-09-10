"""Preserve staged source bytes and assert lane-only changes before execution."""
from pathlib import Path
import hashlib, json, sys
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REF = ROOT / 'data/relay001/continuation_016_signed_transform.refs'
LOG = ROOT / 'logs/relay001/continuation_016_signed_transform'
OLD = 'continuation_016_actual_source'
NEW = 'continuation_016_signed_transform'
records = []
for name in ('quadratic_base.py', 'matched_source.py', 'certify_blocks.py', 'algebra_checks.py'):
    original = (REF/name).read_bytes()
    archive = HERE/'archive'/name
    archive.parent.mkdir(exist_ok=True)
    if archive.exists():
        assert archive.read_bytes() == original
    else:
        archive.write_bytes(original)
    text = original.decode('utf-8')
    count = text.count(OLD)
    assert count == 1, (name, count)
    changed = text.replace(OLD, NEW).encode('utf-8')
    assert changed.replace(NEW.encode(), OLD.encode()) == original
    dest = HERE/name
    if dest.exists():
        assert dest.read_bytes() == changed
    else:
        dest.write_bytes(changed)
    records.append({'name':name,'change':'Exactly one lane-name replacement; no mathematical or arithmetic changes.',
                    'original_sha256':hashlib.sha256(original).hexdigest(),
                    'adapted_sha256':hashlib.sha256(changed).hexdigest()})
dest=LOG/'source_adaptations.json'
payload=json.dumps(records,indent=2)+'\n'
if dest.exists(): assert dest.read_text(encoding='utf-8')==payload
else: dest.write_text(payload,encoding='utf-8')
print(payload)
