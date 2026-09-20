from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
p=Path(__file__).resolve().parent
d=p.parent/'phase_061'/'continuation_003'
sha=lambda b:hashlib.sha256(b).hexdigest()
ds=(d/'SUBMITTED_STATEMENT_REQ2.md').read_bytes();dp=(d/'SUBMITTED_PROOF_REQ2.md').read_bytes()
assert sha(ds)=='fd021720faf12c0c26214612b63a41f56b5359bd0822c63b0eadd50ffa5facec'
assert sha(dp)=='4a1fd659ece98c32cb5bcb7fe655b7c6baa1f94b0322081b5f6c99f10b9bb820'
s=(p/'S2.md').read_bytes()
proof=(p/'P2_CORE.md').read_bytes()+b'\n\n---\n\n# Dependency D: exact complete preceding submitted statement\n\n'+ds+b'\n\n# Dependency D: exact complete preceding submitted proof\n\n'+dp
for name,b in [('P2.md',proof),('SUBMITTED_STATEMENT_REQ2.md',s),('SUBMITTED_PROOF_REQ2.md',proof)]:
    assert not (p/name).exists(),name
    (p/name).write_bytes(b)
req={'statement':s.decode('utf-8'),'proof':proof.decode('utf-8')}
(p/'req2.json').write_text(json.dumps(req,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc).isoformat()
binding={'utc':now,'status':'prepared_not_dispatched','scope':'IV-V only, new complete extension; original UNRESOLVED','statement_file':'SUBMITTED_STATEMENT_REQ2.md','statement_bytes':len(s),'statement_sha256':sha(s),'proof_file':'SUBMITTED_PROOF_REQ2.md','proof_bytes':len(proof),'proof_sha256':sha(proof),'carrying_dependency_statement_sha256':sha(ds),'carrying_dependency_proof_sha256':sha(dp),'exact_dependency_bytes_appended':True,'native_tool':'verify_proof_service','timeout_seconds_unchanged':3600,'configured_model':'gpt-6-astra','configured_effort':'ultra','effective_backend':'UNVERIFIED'}
(p/'INPUT_BINDING_REQ2.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
print(json.dumps(binding,ensure_ascii=True))
