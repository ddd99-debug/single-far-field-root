"""Lossless text transport of existing numerical construction evidence.
No computation, parameter search, modification of originals or mathematical promotion.
"""
from pathlib import Path
from datetime import datetime,timezone
import base64,hashlib,json
A=Path(__file__).resolve().parents[2];O=A/'native/generation/results/c157'
D=A/'coordinator/binary_evidence_001';D.mkdir(exist_ok=False)
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=[]
for p in sorted(O.glob('*.npz')):
    b=p.read_bytes();encoded=base64.b64encode(b).decode('ascii');assert base64.b64decode(encoded)==b
    v={'original_relative_path':'native/generation/results/c157/'+p.name,'original_bytes':len(b),'original_sha256':sha(b),
       'encoding':'base64','data':encoded,'evidence_status':'Original author computation bytes; no acceptance inferred.'}
    q=D/(p.name+'.base64.json');raw=(json.dumps(v,indent=2)+'\n').encode();q.write_bytes(raw)
    rows.append({'original_path':str(p),'original_bytes':len(b),'original_sha256':sha(b),'transport_path':str(q),'transport_sha256':sha(raw),'decoded_exact_equal':True})
(D/'BINARY_COPY_MAP.json').write_bytes((json.dumps({'at':datetime.now(timezone.utc).isoformat(),'copies':rows,'originals_modified':False,'new_numerical_work':False},indent=2)+'\n').encode())
print(json.dumps({'preserved_originals':len(rows),'original_total_bytes':sum(r['original_bytes'] for r in rows)}))
