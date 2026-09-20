from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
p=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
w=json.loads((p/'resp1_wrapper.json').read_text(encoding='utf-8'))
texts=[c['text'] for c in w['content'] if c.get('type')=='text']
assert len(texts)==1
text_bytes=texts[0].encode('utf-8')
target=p/'resp1_text.exact.txt'
assert not target.exists()
target.write_bytes(text_bytes)
r=json.loads(texts[0]);assert r==w['structuredContent']
req=json.loads((p/'req1.json').read_text(encoding='utf-8'))
s=(p/'SUBMITTED_STATEMENT.md').read_bytes();proof=(p/'SUBMITTED_PROOF.md').read_bytes()
assert req['statement'].encode('utf-8')==s
assert req['proof'].encode('utf-8')==proof
assert r['statement'].encode('utf-8')==s
assert r['verdict']=='correct' and not r['verification_report']['critical_errors'] and not r['verification_report']['gaps']
binding={'actual_dispatch_utc':'2026-09-20T12:47:06Z','actual_completion_utc':'2026-09-20T13:00:35Z','native_tool':'verify_proof_service','timeout_seconds_unchanged':3600,'returned_verdict':r['verdict'],'critical_errors':0,'gaps':0,'statement_bytes':len(s),'statement_sha256':sha(s),'proof_bytes':len(proof),'proof_sha256':sha(proof),'native_request_matches_submitted_utf8':True,'returned_statement_matches_submitted_utf8':True,'text_json_equals_structured_object':True,'exposed_text_exact_file':target.name,'exposed_text_bytes':len(text_bytes),'exposed_text_sha256':sha(text_bytes),'proof_echo_exposed':False,'binding_limit':'The actual native call used the exact req1 object. No raw HTTP request or private verifier transcript is exposed or claimed.','format_note':'resp1_text.exact.json is an earlier apply_patch materialization of the exposed text plus a terminal newline; resp1_text.exact.txt preserves precisely the returned text string. Both remain.','in_flight':False}
(p/'RESPONSE_BINDING_REQ1.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
progress=json.loads((p/'PROGRESS.json').read_text(encoding='utf-8'))
progress.update(utc=datetime.now(timezone.utc).isoformat(),question='Req1 I-III correct and scoped acceptance recorded; completing new critical-point and physical rotation-adjoint tests',in_flight_verification=None,new_stage_verifier_requests=1,completed_stage_verifier_requests=1,accepted_scope='req1 I-III only',original_status='UNRESOLVED')
(p/'PROGRESS.json').write_text(json.dumps(progress,indent=2)+'\n',encoding='utf-8')
print(json.dumps(binding))
