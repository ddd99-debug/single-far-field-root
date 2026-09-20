from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
p=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
w=json.loads((p/'resp2_wrapper.json').read_text(encoding='utf-8'))
texts=[x['text'] for x in w['content'] if x.get('type')=='text'];assert len(texts)==1
tb=texts[0].encode('utf-8');target=p/'resp2_text.exact.txt';assert not target.exists();target.write_bytes(tb)
r=json.loads(texts[0]);assert r==w['structuredContent']
req=json.loads((p/'req2.json').read_text(encoding='utf-8'))
s=(p/'SUBMITTED_STATEMENT_REQ2.md').read_bytes();proof=(p/'SUBMITTED_PROOF_REQ2.md').read_bytes()
assert req['statement'].encode('utf-8')==s and req['proof'].encode('utf-8')==proof
assert r['statement'].encode('utf-8')==s
assert r['verdict']=='correct' and not r['verification_report']['critical_errors'] and not r['verification_report']['gaps']
binding={'actual_dispatch_utc':'2026-09-20T13:06:56Z','actual_completion_utc':'2026-09-20T13:18:02Z','native_tool':'verify_proof_service','timeout_seconds_unchanged':3600,'returned_verdict':r['verdict'],'critical_errors':0,'gaps':0,'statement_bytes':len(s),'statement_sha256':sha(s),'proof_bytes':len(proof),'proof_sha256':sha(proof),'native_request_matches_submitted_utf8':True,'returned_statement_matches_submitted_utf8':True,'text_json_equals_structured_object':True,'exposed_text_exact_file':target.name,'exposed_text_bytes':len(tb),'exposed_text_sha256':sha(tb),'proof_echo_exposed':False,'binding_limit':'Exact submitted strings used by actual native tool call. No raw HTTP request or private verifier transcript is exposed or claimed.','in_flight':False}
(p/'RESPONSE_BINDING_REQ2.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
a=json.loads((p/'PROGRESS.json').read_text(encoding='utf-8'))
a.update(utc=datetime.now(timezone.utc).isoformat(),question='Both scoped reviews complete; actual post-local physical tests reached recorded P boundary; saving stage checkpoint',in_flight_verification=None,new_stage_verifier_requests=2,completed_stage_verifier_requests=2,accepted_scope='req1 I-III; req2 IV-V only; V contribution correction preserved',original_status='UNRESOLVED')
(p/'PROGRESS.json').write_text(json.dumps(a,indent=2)+'\n',encoding='utf-8')
print(json.dumps(binding,ensure_ascii=True))
