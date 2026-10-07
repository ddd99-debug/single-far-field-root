from pathlib import Path
import hashlib,json
root=Path.cwd().resolve()
lane=(root/'results/relay001/main/continuation_006').resolve()
manifest=lane/'CHECKSUMS.sha256'
if manifest.exists(): raise RuntimeError('Refusing to replace frozen manifest')
entries=[]
for p in sorted(lane.rglob('*')):
    if not p.is_file() or p==manifest: continue
    assert p.resolve().is_relative_to(lane)
    entries.append((hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(lane).as_posix()))
manifest.write_bytes(''.join(h+'  '+n+'\n' for h,n in entries).encode('utf-8'))
for h,n in entries:
    assert hashlib.sha256((lane/n).read_bytes()).hexdigest()==h,n
print(json.dumps({'manifest_entries':len(entries),'entry_hashes_verified':True,'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),'terminal_verdict':'CHECKPOINT'}))
