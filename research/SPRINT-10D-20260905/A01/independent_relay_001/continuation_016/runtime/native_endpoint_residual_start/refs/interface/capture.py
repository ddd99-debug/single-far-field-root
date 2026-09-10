"""Freeze only the actual source bytes used by this bounded author audit."""
from pathlib import Path
import hashlib,json,datetime
R=Path(__file__).resolve().parent;B=R.parent.parent
sources={
 'root_endpoint_PROOF.md':'continuation_016/root_mellin_endpoint/PROOF.md',
 'kernel_STATEMENT.md':'.runtime/c016_mellin_kernel_001/STATEMENT.md',
 'kernel_PROOF.md':'.runtime/c016_mellin_kernel_001/PROOF.md',
 'SIGNED_TRANSFORM_PROOF.md':'continuation_016/complete_complex_mixed_candidate/snapshot/upstream/mathematics/SIGNED_TRANSFORM_PROOF.md'}
rows=[]
for n,s in sources.items():
 p=B/s;b=p.read_bytes();q=R/'sources'/n;q.parent.mkdir(exist_ok=True)
 with q.open('xb') as f:f.write(b)
 assert q.read_bytes()==p.read_bytes()==b
 rows.append({'path_relative_to_relay':s,'snapshot':'sources/'+n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
v={'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Actual source bytes read for this new bounded author audit; no claim to freeze any future author version. Native Bessel applicability remains conditional on its explicitly named theorem, not a verifier verdict.','sources':rows}
with (R/'SOURCE_BINDING.json').open('xb') as f:f.write((json.dumps(v,indent=2)+'\n').encode())
print(json.dumps(v,indent=2))
