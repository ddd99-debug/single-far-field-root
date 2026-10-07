from pathlib import Path
import hashlib, json

base=Path(__file__).resolve().parent
files=sorted(p for p in base.rglob('*') if p.is_file() and p.name not in {'CHECKSUMS.sha256','BYTE_READBACK.json'})
rows=[]
for p in files:
    data=p.read_bytes()
    rows.append({'path':p.relative_to(base).as_posix(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
(base/'CHECKSUMS.sha256').write_text(''.join(row['sha256']+'  '+row['path']+'\n' for row in rows),encoding='ascii')
(base/'BYTE_READBACK.json').write_text(json.dumps({'scope':'A2 files only; manifests excluded to avoid a hash cycle','files':rows},indent=2),encoding='utf-8')
print(json.dumps({'file_count':len(rows),'files':[r['path'] for r in rows]}))
