"""Bind completed public reads, not acquired-but-unread baseline files."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R = Path(__file__).resolve().parent
refs = R / 'native/generation/data/cb2d/CB2D-R001-20261016.refs'
items = [
    ('R005/results/PROOF.md', 'Full solo read completed before 04:18:46Z; the earlier combined call was truncated and is not the full-read evidence. Original tool returns remain in the chat; no missing tool identifier reconstructed.'),
    ('R005/results/lanes/A/MIXED_BOUNDARY_SYMBOL_001.md', 'Full untruncated public read completed before 04:18:46Z; author scope only.'),
    ('R005/results/lanes/A/MIXED_FINITE_FIBERS_003.md', 'Full untruncated public read completed before 04:18:46Z; author scope only.'),
    ('R003/results/math/M_MIXED_COLLAR_004.md', 'Full public tool output chunk fef6dd. The preceding mistyped 61016 path failed and supplied no text.'),
    ('R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md', 'Full public tool output chunk e0bd5c.'),
    ('R005/results/lanes/A/FULL_SOURCE_PRODUCT_AND_CYCLE_004.md', 'Full public tool output chunk 48d621; author scope, no inherited C review.')
]
rows = []
for rel, evidence in items:
    data = (refs / rel).read_bytes()
    rows.append({'reference': rel, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
        'reading_scope': 'FULL_BODY_READ', 'evidence': evidence})
record = {'recorded_at_utc': datetime.now(timezone.utc).isoformat(), 'round': 'CB2D-R006',
    'role': 'outer supervisor; same native main separately preserves its own full mathematical reads',
    'scope_limit': 'Acquired baseline files are not thereby read; these reads are not an independent proof acceptance.',
    'fixed_inputs': 'R006 TASK reread in full public chunk 4b8d27; REVIEW_AND_TARGET reread in full chunk 6ac28f; preflight binds raw input bytes separately.',
    'files': rows}
dest = R / 'SUPERVISOR_READING_001.json'
assert not dest.exists()
dest.write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'files_read': len(rows), 'record': dest.name}, ensure_ascii=False))
