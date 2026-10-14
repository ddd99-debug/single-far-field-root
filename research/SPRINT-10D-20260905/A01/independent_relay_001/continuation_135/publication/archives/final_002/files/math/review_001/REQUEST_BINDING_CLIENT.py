from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, re
R=Path(__file__).resolve().parents[1]
O=R/'native/generation/results/c135/review_001'
v=Path('C:/Users/dell/src/Rethlas/agents/verification/results/20261014T183732Z_33dcfabd8a37')
request=json.loads((O/'REQUEST.json').read_bytes())
prompt=(v/'prompt.md').read_bytes()
expected=('Run_id: '+v.name+'. Statement: '+request['statement']+'. Proof:\n'+request['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode('utf-8')
assert prompt==expected.replace(b'\n',b'\r\n'), 'Installed verifier prompt differs beyond Windows newline translation'
head=(v/'log.md').read_text(encoding='utf-8',errors='replace').splitlines()[:35]
safe=[line for line in head if re.match(r'^(started_at_utc:|command:|model:|provider:|reasoning effort:|session id:)',line)]
value={'at':datetime.now(timezone.utc).isoformat(),'native_run_id':v.name,
 'request_sha256':hashlib.sha256((O/'REQUEST.json').read_bytes()).hexdigest(),
 'native_prompt_sha256':hashlib.sha256(prompt).hexdigest(),'native_prompt_byte_match_to_lf_request':False,
 'native_prompt_exact_match_after_windows_newline_translation':True,
 'logical_prompt_sha256':hashlib.sha256(expected).hexdigest(),
 'initial_binding_failure':'Initial byte comparison did not account for Windows write_text CRLF translation; mathematical request not changed or resubmitted.',
 'selected_launch_metadata':safe,'full_log_exported':False,
 'backend_identity':'UNKNOWN','client_launch_metadata_is_not_backend_attestation':True}
(O/'NATIVE_REQUEST_BINDING.json').write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
print(json.dumps(value),flush=True)
