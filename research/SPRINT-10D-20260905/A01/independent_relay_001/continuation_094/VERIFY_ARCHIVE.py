"""Read-only verification of this exact curated archive."""
from pathlib import Path
import hashlib, json

root = Path(__file__).resolve().parent
count = 0
for line in (root / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, relative = line.split('  ', 1)
    file = (root / relative).resolve()
    assert file.is_relative_to(root) and file.is_file(), relative
    assert hashlib.sha256(file.read_bytes()).hexdigest() == digest, relative
    count += 1
print(json.dumps({'checked_files': count, 'all_exact': True, 'mathematical_verdict': 'This only verifies bytes, not the theorem.'}))
