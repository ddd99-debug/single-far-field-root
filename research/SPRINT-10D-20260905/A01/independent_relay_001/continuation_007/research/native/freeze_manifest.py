from pathlib import Path
import hashlib,json,sys
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_007'
manifest=lane/'CHECKSUMS.sha256'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def files():
    paths=sorted(p for p in lane.rglob('*') if p.is_file() and p!=manifest)
    for p in paths:
        assert p.resolve().is_relative_to(lane)
    return paths
if sys.argv[1]=='capture':
    assert not manifest.exists(), 'Frozen manifest already exists'
    manifest.write_text(''.join(f'{sha(p)}  {p.relative_to(lane).as_posix()}\n' for p in files()),encoding='utf-8')
elif sys.argv[1]!='verify':
    raise SystemExit('capture or verify')
entries={}
for line in manifest.read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    assert name not in entries
    entries[name]=digest
current={p.relative_to(lane).as_posix():sha(p) for p in files()}
assert current==entries, 'Frozen continuation changed or inventory differs'
print(json.dumps({'all_assertions_passed':True,'file_count':len(entries),'manifest_sha256':sha(manifest),'writes_after_freeze':False}))
