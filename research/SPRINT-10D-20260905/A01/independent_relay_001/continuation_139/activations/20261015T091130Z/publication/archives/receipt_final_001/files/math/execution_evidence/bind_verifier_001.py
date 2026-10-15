from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re
A=Path(__file__).resolve().parents[1];O=A/'native/generation/results/c139/review_001'
VROOT=Path('C:/Users/dell/src/Rethlas/agents/verification/results')
sha=lambda b:hashlib.sha256(b).hexdigest()
request_raw=(O/'REQUEST.json').read_bytes();request=json.loads(request_raw)
prefix=sha(request['statement'].encode())[:12]
found=[]
for V in VROOT.glob('*_'+prefix+'*'):
 p=V/'prompt.md'
 if not p.is_file():continue
 logical=('Run_id: '+V.name+'. Statement: '+request['statement']+'. Proof:\n'+request['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode('utf-8')
 raw=p.read_bytes()
 if raw in (logical,logical.replace(b'\n',b'\r\n')):found.append((V,raw,logical))
assert len(found)==1,'Need exactly one fully matching native prompt; do not infer unknown binding'
V,prompt,logical=found[0];head=[]
with (V/'log.md').open(encoding='utf-8',errors='replace') as f:
 for i,line in enumerate(f):
  if i>=35:break
  if re.match(r'^(started_at_utc:|command:|model:|provider:|reasoning effort:|session id:)',line):head.append(line.rstrip())
value={'at':datetime.now(timezone.utc).isoformat(),'native_run_id':V.name,'request_sha256':sha(request_raw),'native_prompt_sha256':sha(prompt),'native_prompt_exact_match_after_windows_newline_translation':prompt==logical.replace(b'\n',b'\r\n'),'native_prompt_exact_logical_bytes':prompt==logical,'logical_prompt_sha256':sha(logical),'selected_launch_metadata':head,'full_log_exported':False,'backend_identity':'UNKNOWN','client_launch_metadata_is_not_backend_attestation':True}
(O/'NATIVE_REQUEST_BINDING.json').write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
if (O/'ACTUAL_RESPONSE.json').exists() and (V/'verification.json').exists():
 raw=(V/'verification.json').read_bytes();actual=(O/'ACTUAL_RESPONSE.json').read_bytes();assert json.loads(raw)==json.loads(actual),'Native/API response differs'
 (O/'NATIVE_VERIFICATION.json').write_bytes(raw)
 response={'at':datetime.now(timezone.utc).isoformat(),'native_run_id':V.name,'native_verification_bytes':len(raw),'native_verification_sha256':sha(raw),'api_response_sha256':sha(actual),'semantic_match':True,'verdict':json.loads(raw).get('verdict'),'scope':'Only the bound immutable packet; no global CB or Lean promotion'}
 (O/'NATIVE_RETURN_BINDING.json').write_text(json.dumps(response,indent=2)+'\n',encoding='utf-8');value['return_binding']=response
print(json.dumps(value,indent=2))
