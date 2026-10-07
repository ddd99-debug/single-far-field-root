"""Seal only this continuation; never touch earlier manifests."""
from pathlib import Path
import hashlib,json,datetime
P=Path(__file__).resolve().parent
manifest=P/'CHECKSUMS.sha256'
if manifest.exists(): raise RuntimeError('Manifest already exists; do not rewrite')
files=sorted(p for p in P.rglob('*') if p.is_file())
lines=[]
for p in files:
    lines.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(P).as_posix())
manifest.write_bytes(('\n'.join(lines)+'\n').encode('utf8'))
for line in manifest.read_text(encoding='utf8').splitlines():
    h,rel=line.split('  ',1)
    assert hashlib.sha256((P/rel).read_bytes()).hexdigest()==h,rel
print(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verified_entries':len(files),'total_files_including_manifest':len(files)+1,'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),'pending_requests':0}))
