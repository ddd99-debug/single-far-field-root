"""Capture the frozen root tangential model, privately and byte-exactly."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
P=Path(__file__).resolve().parent;B=P.parent.parent
source=B/'continuation_016/root_tangential_borel/PROOF.md'
raw=source.read_bytes()
assert len(raw)==8891
assert hashlib.sha256(raw).hexdigest()=='aaf98a8d00056736984dc3b6d29029ec3475a0701fbbca45efb1cca054ab1272'
with (P/'ROOT_TANGENTIAL_PROOF.snapshot.md').open('xb') as f:f.write(raw)
assert (P/'ROOT_TANGENTIAL_PROOF.snapshot.md').read_bytes()==raw==source.read_bytes()
binding={'source':str(source),'snapshot':'ROOT_TANGENTIAL_PROOF.snapshot.md','bytes':len(raw),
 'sha256':hashlib.sha256(raw).hexdigest(),'observed_utc':datetime.now(timezone.utc).isoformat(),
 'byte_exact':True,'scope':'whole frozen root AUTHOR model proof; no fresh verdict premise; the needed argument will be reproduced',
 'live_sources_read':False,'POST':False}
with (P/'SOURCE_BINDING.json').open('x',encoding='utf-8',newline='\n') as f:json.dump(binding,f,indent=2);f.write('\n')
print(json.dumps(binding,indent=2))
