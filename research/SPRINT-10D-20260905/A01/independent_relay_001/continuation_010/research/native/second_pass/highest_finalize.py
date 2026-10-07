"""Freeze hashes for this worker's unique artifacts; no shared-state mutation."""
import hashlib
from pathlib import Path

root=Path.cwd()
results=Path('results/relay001/continuation_010_second_pass')
logs=Path('logs/relay001/continuation_010_second_pass')
out=results/'highest_artifacts'/'CHECKSUMS.sha256'
files=[]
for directory in (results,logs):
    for p in directory.glob('highest*'):
        if p.is_file():files.append(p)
        elif p.is_dir():files.extend(x for x in p.rglob('*') if x.is_file() and x!=out)
with out.open('w',encoding='utf8',newline='\n') as f:
    for p in sorted(files):f.write(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.as_posix()+'\n')
print('Hashed',len(files),'worker-owned files; checksum file and native shared memory excluded.')
