from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
files=sorted([f for f in p.iterdir() if f.is_file() and f.name!='CHECKSUMS.sha256'],key=lambda x:x.name.lower())
lines=[hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name for f in files]
(p/'CHECKSUMS.sha256').write_bytes(('\n'.join(lines)+'\n').encode('utf-8'))
for line in (p/'CHECKSUMS.sha256').read_text().splitlines():
 h,n=line.split('  ',1)
 assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
print(json.dumps({'files_hashed_and_checked':len(files),'request_sha256':hashlib.sha256((p/'req1.json').read_bytes()).hexdigest(),'response_sha256':hashlib.sha256((p/'resp1.json').read_bytes()).hexdigest(),'terminal':'CHECKPOINT','original':'UNRESOLVED'}))
