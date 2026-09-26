from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
rows=(root/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines()
seen=set()
for row in rows:
    digest,name=row.split('  ',1)
    path=(root/name).resolve()
    assert path.is_relative_to(root) and path!=root and name not in seen
    seen.add(name)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest, name
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256'}
assert actual==seen, (actual-seen,seen-actual)
print('All exact curated archive files verified:',len(seen))
