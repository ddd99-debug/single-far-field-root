from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
out = Path(__file__).resolve().parent
assert out.name == 'v2' and out.parent.name == 'operator_countermodel_review'
base = out.parent.parent
author = base / 'operator_countermodel'
assert not (out / 'FREEZE_MANIFEST.json').exists(), 'Freeze is write-once'
assert not (out / 'CHECKSUMS.sha256').exists(), 'Freeze is write-once'

sha = lambda data: hashlib.sha256(data).hexdigest()
source_specs = [
    ('INFINITE_BASELINE_PROOF.md', 'initial_author_snapshots', '680de0c543d31981073605ef94f7bec2a1eb01c295f2d07b541c047f7065b043'),
    ('INFINITE_BASELINE_STATEMENT.md', 'initial_author_snapshots', 'fa34fd69ed4f0a09824b36b1b707c27df9059cf227cd6e5236eae49ecfe38bbb'),
    ('INFINITE_BASELINE_PROOF_v2.md', 'final_author_snapshots', '48c34189ef523880d7634395844459d677e10206a80bbf00f49de84800e72bf5'),
    ('INFINITE_BASELINE_STATEMENT_v2.md', 'final_author_snapshots', '1fa7b0dd084e91017faac6b111c88b01decafd52c9cee9844945fd44f811859d'),
]
sources = []
for name, subdir, expected in source_specs:
    data = (author / name).read_bytes()
    assert sha(data) == expected, name
    snap = out / subdir / name
    assert snap.read_bytes() == data, name
    sources.append(dict(source=str(author / name), snapshot=snap.relative_to(out).as_posix(), bytes=len(data), sha256=expected))

old_specs = {
    'AUDIT.md': '739eb97e8ebadb838089705d6e5a3515c1b5a3629def27f15eb979507e8224e3',
    'AUTHOR_PROOF_AUDIT.md': '21e19f71f0360cdda5a2e620a741ca8c2b490ee031f9cb3f54cadb1ea1de1bad',
    'FOUR_WEIGHT_INDEPENDENT_CHECK.md': 'cddd69383564c3a12e767d1d07db548afa63190b68e9737b91d156b35d72acd2',
    'INITIAL_THREE_WEIGHT_REVIEW.md': '2e1db01f04eb8fbcb4a000504ba2129e738aa200d65a0a228ce16c8ed8f0a451',
    'FREEZE_MANIFEST.json': 'b8b438ebbab5bc9620ba4ba5d4506488392474777808783d8a0a3c7b0325fb14',
    'CHECKSUMS.sha256': 'd1c9b8446c72251d89a481aa980524b0f6804519cb5b9020bcd29670d14c1b00',
}
for name, expected in old_specs.items():
    assert sha((out.parent / name).read_bytes()) == expected, 'Old v1 changed: ' + name

now = datetime.now(timezone.utc).isoformat()
audit = out / 'AUDIT.md'
body = audit.read_text(encoding='utf-8')
assert body.count('FREEZE_UTC_PENDING') == 1
audit.write_text(body.replace('FREEZE_UTC_PENDING', now), encoding='utf-8', newline='\n')
records = []
for p in sorted(out.rglob('*')):
    if p.is_file():
        data = p.read_bytes()
        records.append(dict(path=p.relative_to(out).as_posix(), bytes=len(data), sha256=sha(data)))
manifest = dict(
    frozen_at=now,
    reviewer='/root/azimuthal_audit',
    finding='No material mathematical gap found in the complete revised abstract theorem and proof',
    native_verification_performed_by_reviewer=False,
    original_goal='UNRESOLVED',
    sources=sources,
    unchanged_v1_review_hashes=old_specs,
    file_count=len(records),
    files=records,
)
(out / 'FREEZE_MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
checksum_paths = sorted(p for p in out.rglob('*') if p.is_file() and p.name != 'CHECKSUMS.sha256')
checksums = ''.join(sha(p.read_bytes()) + '  ' + p.relative_to(out).as_posix() + '\n' for p in checksum_paths)
(out / 'CHECKSUMS.sha256').write_text(checksums, encoding='utf-8', newline='\n')
for entry in records:
    p = out / entry['path']
    assert len(p.read_bytes()) == entry['bytes']
    assert sha(p.read_bytes()) == entry['sha256']
for line in checksums.splitlines():
    expected, name = line.split('  ', 1)
    assert sha((out / name).read_bytes()) == expected
print(json.dumps(dict(frozen_at=now, files=len(checksum_paths)+1, hashes={name:sha((out/name).read_bytes()) for name in ['AUDIT.md','INDEPENDENT_DERIVATION.md','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}), ensure_ascii=False, indent=2))
