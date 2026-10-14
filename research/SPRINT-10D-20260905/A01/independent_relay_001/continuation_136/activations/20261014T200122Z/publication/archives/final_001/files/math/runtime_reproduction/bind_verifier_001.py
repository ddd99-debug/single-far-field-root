from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, re
A=Path(__file__).resolve().parents[1]
O=A/'native/generation/results/c136/review_001'
V=Path('C:/Users/dell/src/Rethlas/agents/verification/results/20261014T203609Z_fd03490f3bc4')
sha=lambda b:hashlib.sha256(b).hexdigest()
request=json.loads((O/'REQUEST.json').read_bytes())
prompt=(V/'prompt.md').read_bytes()
logical=('Run_id: '+V.name+'. Statement: '+request['statement']+'. Proof:\n'+request['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode('utf-8')
assert prompt==logical.replace(b'\n',b'\r\n')
head=(V/'log.md').read_text(encoding='utf-8',errors='replace').splitlines()[:35]
safe=[line for line in head if re.match(r'^(started_at_utc:|command:|model:|provider:|reasoning effort:|session id:)',line)]
value={'at':datetime.now(timezone.utc).isoformat(),'native_run_id':V.name,'request_sha256':sha((O/'REQUEST.json').read_bytes()),'native_prompt_sha256':sha(prompt),'native_prompt_exact_match_after_windows_newline_translation':True,'logical_prompt_sha256':sha(logical),'selected_launch_metadata':safe,'full_log_exported':False,'backend_identity':'UNKNOWN','client_launch_metadata_is_not_backend_attestation':True}
(O/'NATIVE_REQUEST_BINDING.json').write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
print(json.dumps(value))
