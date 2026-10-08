"""Derive the already-used supported pause adapter for this exact stage; no RPC runs here."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
B=R/'continuation_131/CB_EXACT_MECHANISM_01'
old=R/'continuation_130/CB_PHASE_CERT_01/runtime/pause_same_goal_001.py'
new=B/'runtime/pause_same_goal_001.py'
raw=old.read_bytes()
assert not new.exists()
s=raw.decode('utf-8')
assert s.count('01a11a12-42b6-7b93-b208-784587171330')==1
s=s.replace('01a11a12-42b6-7b93-b208-784587171330','01a11b2c-b42d-7002-990d-e8f3fb00508e')
s=s.replace('cb_phasecert01_supported_goal_close','cb_exact_mechanism01_supported_goal_close')
new.write_bytes(s.encode('utf-8'))
rec={'at':datetime.now(timezone.utc).isoformat(),'source':str(old),'source_sha256':hashlib.sha256(raw).hexdigest(),'derived':str(new),'derived_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'changes':['Exact observed current main turn ID','Current finite client name'],'RPC_calls_executed':0,'Goal_writes':0,'new_model_requests':0,'shared_services_changed':0}
f=B/'runtime/PAUSE_ADAPTER_DERIVATION_001.json'
assert not f.exists()
f.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(rec,ensure_ascii=False))

