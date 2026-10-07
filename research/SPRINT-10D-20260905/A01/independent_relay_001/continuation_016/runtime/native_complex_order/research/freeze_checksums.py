"""Freeze this exact lane only; hashes do not constitute proof verification."""
from pathlib import Path
import hashlib,json

root=Path.cwd().resolve();pid='relay001/continuation_016_complex_order'
dest=root/'results'/pid/'CHECKSUMS.sha256'
folders=[root/'results'/pid,root/'logs'/pid,root/'memory'/pid,root/'data'/f'{pid}.refs']
paths=[root/'AGENTS.md',root/'data'/f'{pid}.md']
for folder in folders:
    assert folder.resolve().is_relative_to(root)
    paths.extend(p for p in folder.rglob('*') if p.is_file() and p.resolve()!=dest.resolve())
paths=sorted(set(paths),key=lambda p:p.relative_to(root).as_posix())
rows=[]
for path in paths:
    assert path.resolve().is_relative_to(root)
    rows.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(root).as_posix())
dest.write_text('\n'.join(rows)+'\n',encoding='utf-8')
# Re-read every actual byte after writing the manifest.
for row in dest.read_text(encoding='utf-8').splitlines():
    expected,relative=row.split('  ',1)
    path=(root/relative).resolve();assert path.is_relative_to(root)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==expected
print(json.dumps({'manifest':dest.relative_to(root).as_posix(),'files_bound':len(rows),'all_recomputed_hashes_match':True,'manifest_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()},indent=2))
