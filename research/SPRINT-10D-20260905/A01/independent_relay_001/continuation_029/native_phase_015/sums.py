from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
files=sorted(x for x in p.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256')
lines=[]
for x in files:lines.append(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+x.relative_to(p).as_posix())
(p/'CHECKSUMS.sha256').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
print(json.dumps({'files_hashed':len(files),'manifest':'CHECKSUMS.sha256'}))
