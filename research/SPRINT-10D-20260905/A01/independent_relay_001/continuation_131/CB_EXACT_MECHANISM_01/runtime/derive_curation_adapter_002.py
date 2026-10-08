"""Versioned actual T036 FINAL_READY schema binding; no source/guard mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
B = Path(__file__).resolve().parents[1]
H = B / 'runtime/publication'
src = H / 'curate_private_stage_001.py'
dst = H / 'curate_private_stage_002.py'
receipt = B / 'runtime/CURATION_ADAPTER_DERIVATION_002.json'
old = src.read_bytes()
needle = b"ready['logical_stage']"
replacement = b"ready['stage']"
assert old.count(needle) == 1
assert not dst.exists() and not receipt.exists()
new = old.replace(needle, replacement)
dst.write_bytes(new)
assert src.read_bytes() == old
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt.write_text(json.dumps({
    'at': datetime.now(timezone.utc).isoformat(),
    'source': src.name, 'source_bytes': len(old), 'source_sha256': sha(old),
    'derived': dst.name, 'derived_bytes': len(new), 'derived_sha256': sha(new),
    'single_change': "ready['logical_stage'] -> ready['stage']",
    'reason': 'Actual T036 FINAL_READY schema uses stage; discovered before execution.',
    'original_preserved': True, 'privacy_policy_guards_changed': False,
    'native_or_mathematical_bytes_changed': False,
    'curation_executed_by_this_derivation': False
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'status': 'CURATION_ADAPTER_002_DERIVED', 'source_preserved': True, 'guards_unchanged': True}))
