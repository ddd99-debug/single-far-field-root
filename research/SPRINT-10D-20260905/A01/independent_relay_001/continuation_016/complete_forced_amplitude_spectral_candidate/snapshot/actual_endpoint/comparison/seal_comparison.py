from pathlib import Path
from datetime import datetime, timezone
import hashlib,json

ROOT=Path(__file__).resolve().parent
assert ROOT.name=='comparison' and ROOT.parent.name=='c016_actual_endpoint_attack_001'
RELAY=ROOT.parents[2]
assert RELAY.name=='independent_relay_001'
src=RELAY/'.runtime/generation/results/relay001/continuation_016_mellin_borel/PROOF_NEW.md'
sha=lambda b:hashlib.sha256(b).hexdigest()
data=src.read_bytes()
with (ROOT/'NATIVE_PROOF_NEW.snapshot.md').open('xb') as f:f.write(data)
assert (ROOT/'NATIVE_PROOF_NEW.snapshot.md').read_bytes()==data
binding={'source_relative_to_relay':src.relative_to(RELAY).as_posix(),'snapshot':'NATIVE_PROOF_NEW.snapshot.md','bytes':len(data),'sha256':sha(data),'observed_utc':datetime.now(timezone.utc).isoformat(),'complete_read_tool':'c28371','source_changed':False,'status':'AUTHOR_SOURCE_NOT_FRESH_ACCEPTANCE'}
with (ROOT/'SOURCE_BINDING.json').open('xb') as f:f.write((json.dumps(binding,indent=2)+'\n').encode())
rows=[]
for p in sorted(ROOT.iterdir()):
    if p.is_file() and p.name not in ('MANIFEST.json','CHECKSUMS.sha256','ACTUAL_SEAL_RECEIPT.json'):
        b=p.read_bytes();rows.append({'path':p.name,'bytes':len(b),'sha256':sha(b)})
mb=(json.dumps({'format':'scoped-byte-manifest-v1','status':'AUTHOR_NOT_FRESH_VERIFIED','files':rows},indent=2)+'\n').encode()
cb=''.join(f"{r['sha256']}  {r['path']}\n" for r in rows).encode()
with (ROOT/'MANIFEST.json').open('xb') as f:f.write(mb)
with (ROOT/'CHECKSUMS.sha256').open('xb') as f:f.write(cb)
for r in rows:
    b=(ROOT/r['path']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
receipt={'observed_utc':datetime.now(timezone.utc).isoformat(),'all_listed_bytes_readback_match':True,'native_source_readback_match':src.read_bytes()==data,'manifest_sha256':sha(mb),'checksums_sha256':sha(cb),'files':rows,'no_mathematical_solver_or_native_run':True}
rb=(json.dumps(receipt,indent=2)+'\n').encode()
with (ROOT/'ACTUAL_SEAL_RECEIPT.json').open('xb') as f:f.write(rb)
print(json.dumps(receipt,indent=2))
