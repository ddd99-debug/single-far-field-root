from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def sha(b):return hashlib.sha256(b).hexdigest()
rows=[]
for q in sorted(p.rglob('*'),key=lambda x:str(x.relative_to(p)).lower()):
 if not q.is_file() or q.name=='CHECKSUMS.sha256':continue
 rows.append(sha(q.read_bytes())+'  '+str(q.relative_to(p)).replace('\\','/'))
manifest='\n'.join(rows)+'\n'
(p/'CHECKSUMS.sha256').write_bytes(manifest.encode())
for row in rows:
 h,n=row.split('  ',1)
 assert sha((p/n).read_bytes())==h,n
for n,s,pf in [('req1.json','S.md','P.md'),('req2.json','S2.md','P2.md')]:
 r=json.loads((p/n).read_bytes())
 assert r['statement'].encode()==(p/s).read_bytes()
 assert r['proof'].encode()==(p/pf).read_bytes()
print(json.dumps({'files_hashed':len(rows),'manifest_sha256':sha(manifest.encode()),'hash_mismatches':0,'actual_request_proof_bindings_unchanged':True},indent=2))
