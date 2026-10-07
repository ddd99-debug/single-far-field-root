from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parent;B=R.parent.parent
base='continuation_016/complete_complex_mixed_candidate/snapshot/upstream/mathematics/'
native='continuation_016/runtime/native_mixed_lower/'
ss={
 'EXPLORATION.md':'continuation_016/root_actual_endpoint_exploration/EXPLORATION.md',
 'ACTUAL_SOURCE_PROOF.md':base+'ACTUAL_SOURCE_PROOF.md',
 'M02_COMPLETE_PROOF.md':base+'M02_COMPLETE_PROOF.md',
 'SIGNED_TRANSFORM_PROOF.md':base+'SIGNED_TRANSFORM_PROOF.md',
 'AUDIT.md':native+'research/AUDIT.md',
 'HEAD_SENSITIVITY_PROOF.md':native+'research/HEAD_SENSITIVITY_PROOF.md',
 'SHARPER_PATH_ERROR.md':native+'research/SHARPER_PATH_ERROR.md',
 'kernel_PROOF.md':'.runtime/c016_mellin_kernel_001/PROOF.md',
 'kernel_STATEMENT.md':'.runtime/c016_mellin_kernel_001/STATEMENT.md',
 'certify_blocks.py':native+'research/certify_blocks.py',
 'block_02_certificate.json':native+'logs/block_02_certificate.json'}
rows=[]
for n,s in ss.items():
 p=B/s;b=p.read_bytes();q=R/'sources'/n;q.parent.mkdir(exist_ok=True)
 with q.open('xb') as f:f.write(b)
 assert q.read_bytes()==p.read_bytes()==b
 rows.append({'source_relative_to_relay':s,'snapshot':'sources/'+n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
v={'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Actual immutable source bytes. Source mathematical hypotheses remain explicit; no new certificate execution or fresh-verifier acceptance.','sources':rows}
with (R/'SOURCE_BINDING.json').open('xb') as f:f.write((json.dumps(v,indent=2)+'\n').encode())
print(json.dumps(v,indent=2))
