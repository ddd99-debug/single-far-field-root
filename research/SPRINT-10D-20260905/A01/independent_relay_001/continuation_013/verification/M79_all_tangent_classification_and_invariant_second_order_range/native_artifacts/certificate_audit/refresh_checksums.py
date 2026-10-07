"""Hash only this verifier-private audit tree; no computational replay."""
from pathlib import Path
import hashlib
out=Path(__file__).resolve().parent
rows=[]
for path in sorted(out.rglob('*')):
    if path.is_file() and path.name!='CHECKSUMS.sha256':
        rows.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(out).as_posix())
(out/'CHECKSUMS.sha256').write_text('\n'.join(rows)+'\n')
print('Hashed',len(rows),'fresh audit files')
