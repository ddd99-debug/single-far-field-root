from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
P=Path(__file__).resolve().parent;B=P.parent.parent
src=B/'continuation_016/root_tangential_borel/PROOF.md'
raw=src.read_bytes();dest=P/'SOURCE_PROOF.md';assert not dest.exists();dest.write_bytes(raw)
obj={'source_path':str(src),'snapshot_path':dest.name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'captured_utc':datetime.now(timezone.utc).isoformat(),'complete_read_tool':'c3950c','scope':'Independent author mathematical cross-check only. No fresh verifier and no active native/output read.'}
(P/'SOURCE_BINDING.json').write_bytes((json.dumps(obj,indent=2)+'\n').encode())
print(json.dumps(obj,indent=2))

