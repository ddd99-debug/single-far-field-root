from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
files=sorted(q for q in p.rglob('*') if q.is_file() and q.name!='CHECKSUMS.sha256')
lines=[hashlib.sha256(q.read_bytes()).hexdigest()+'  '+q.relative_to(p).as_posix() for q in files]
(p/'CHECKSUMS.sha256').write_bytes(('\n'.join(lines)+'\n').encode())
bad=[]
for line in lines:
    h,n=line.split('  ',1)
    if hashlib.sha256((p/n).read_bytes()).hexdigest()!=h:bad.append(n)
assert not bad
print(json.dumps({'files':len(files),'mismatches':bad,'manifest_sha256':hashlib.sha256((p/'CHECKSUMS.sha256').read_bytes()).hexdigest()}))
