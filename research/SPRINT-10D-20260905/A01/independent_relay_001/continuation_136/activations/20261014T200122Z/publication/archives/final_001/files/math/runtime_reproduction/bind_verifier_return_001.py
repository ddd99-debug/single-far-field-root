from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]
O=A/'native/generation/results/c136/review_001'
source=Path('C:/Users/dell/src/Rethlas/agents/verification/results/20261014T203609Z_fd03490f3bc4/verification.json')
raw=source.read_bytes(); response=(O/'ACTUAL_RESPONSE.json').read_bytes()
assert source.read_bytes()==raw and json.loads(raw)==json.loads(response)
sha=lambda b:hashlib.sha256(b).hexdigest()
(O/'NATIVE_VERIFICATION_RETURN.json').write_bytes(raw)
record={'at':datetime.now(timezone.utc).isoformat(),'native_run_id':source.parent.name,'native_output_bytes':len(raw),'native_output_sha256':sha(raw),'api_response_sha256':sha(response),'json_semantic_equality':True,'native_response_saved_without_rewriting':True,'full_native_log_exported':False,'verdict':json.loads(raw)['verdict'],'scope':'Frozen packet001 only. General N and CB OPEN; author followthrough not reviewed; no priority or canonical promotion.'}
(O/'NATIVE_RETURN_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))
