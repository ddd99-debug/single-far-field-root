from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
F=A/'math/frozen/packet001';R=A/'native/review_001/input/frozen'
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((F/'FREEZE_MANIFEST.json').read_bytes());rows=[]
for v in m['files']:
    b=(F/v['path']).read_bytes()
    assert len(b)==v['bytes'] and sha(b)==v['sha256'],v['path']
    assert (R/v['path']).read_bytes()==b,v['path']
    rows.append({'path':v['path'],'bytes':len(b),'sha256':sha(b),'review_input_equal':True})
t=(A/'input/TASK.txt').read_bytes()
assert t==Path('E:/W8_RETHLAS_ACTUAL_FORCED_COLLAR_TEST_20261027.txt').read_bytes()
assert t==(A/'native/review_001/input/TASK.txt').read_bytes()
r={'at':datetime.now(timezone.utc).isoformat(),'task_bytes':len(t),'task_sha256':sha(t),'original_attachment_equal':True,'frozen_packet_unchanged':True,'review_copy_equal':True,'statement_sha256':m['statement_sha256'],'proof_sha256':m['proof_sha256'],'files':rows,'scope':'Byte identity only; not mathematical verification'}
(A/'coordinator/FROZEN_BYTE_CHECK.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'files_checked':len(rows),'task_bytes':len(t),'all_equal':True,'statement_sha256':m['statement_sha256'],'proof_sha256':m['proof_sha256']}))
