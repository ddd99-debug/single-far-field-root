"""Noncyclic manifest of this completed verifier-private replay lane."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
target=root/'CHECKSUMS.sha256'
paths=sorted(p for p in root.rglob('*') if p.is_file() and p != target)
target.write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n' for p in paths),encoding='utf-8')
print(f'{len(paths)} static source and evidence files hashed; manifest itself excluded.')
