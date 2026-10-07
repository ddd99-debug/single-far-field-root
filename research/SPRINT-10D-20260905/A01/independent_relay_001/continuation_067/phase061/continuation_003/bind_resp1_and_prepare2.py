from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
w=json.loads((p/'resp1_exposed_wrapper.json').read_text(encoding='utf-8'))
texts=[x['text'] for x in w['content'] if x['type']=='text']
assert len(texts)==1
(p/'resp1_exposed_text.json').write_bytes(texts[0].encode('utf-8'))
o=json.loads(texts[0]);assert o==w['structuredContent']
(p/'resp1_structured.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
req=json.loads((p/'req1.json').read_text(encoding='utf-8'))
assert o['statement']==req['statement']
assert req['statement'].encode()==(p/'SUBMITTED_STATEMENT.md').read_bytes()
assert req['proof'].encode()==(p/'SUBMITTED_PROOF.md').read_bytes()
(p/'VERIFIER_REPORT_REQ1.md').write_text(o['verification_report']['summary']+'\n\nCritical errors: '+json.dumps(o['verification_report']['critical_errors'])+'\nGaps: '+json.dumps(o['verification_report']['gaps'])+'\n',encoding='utf-8')
b={'utc':utc,'verdict':o['verdict'],'critical_errors':len(o['verification_report']['critical_errors']),'gaps':len(o['verification_report']['gaps']),'statement_return_exact_match':True,'request_files_exact_match':True,'proof_echo_exposed':False,'private_transcripts_read':False,'raw_HTTP_available':False,'exposed_text_bytes':len(texts[0].encode()),'exposed_text_sha256':hashlib.sha256(texts[0].encode()).hexdigest()}
(p/'RESPONSE_BINDING_REQ1.json').write_text(json.dumps(b,indent=2)+'\n',encoding='utf-8')
c=json.loads((p/'CALL_RECORD.json').read_text(encoding='utf-8'))
c.update(actual_dispatch_utc='2026-09-20T09:25:30Z',actual_return_utc='2026-09-20T09:38:04Z',actual_dispatch_time_precision='actual clock returned by dispatch cell20',status='COMPLETED_CORRECT_0_0',response_binding='RESPONSE_BINDING_REQ1.json')
(p/'CALL_RECORD.json').write_text(json.dumps(c,indent=2)+'\n',encoding='utf-8')
# Distinct downstream extension, with the complete earlier proof supplied anew.
s=req['statement']+'\n\n---\n\n'+(p/'S_E.md').read_text(encoding='utf-8')
pe=(p/'P_E.md').read_text(encoding='utf-8')
proof=pe+'\n\n---\n\n# Complete exact dependency: prior submitted proof (A)-(D)\n\n'+req['proof']
for name,text in [('S2.md',s),('P2.md',proof),('SUBMITTED_STATEMENT_REQ2.md',s),('SUBMITTED_PROOF_REQ2.md',proof)]:
 (p/name).write_bytes(text.encode('utf-8'))
q={'statement':s,'proof':proof}
(p/'req2.json').write_text(json.dumps(q,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
bindings={'utc':utc,'status':'PREPARED_NOT_YET_DISPATCHED','new_scope':'E actual full-objective descent; A-D supplied completely as dependencies','statement_bytes':len(s.encode()),'statement_sha256':hashlib.sha256(s.encode()).hexdigest(),'proof_bytes':len(proof.encode()),'proof_sha256':hashlib.sha256(proof.encode()).hexdigest(),'utf8':'LF without BOM','timeout_seconds_existing_unchanged':3600,'stage_request_ordinal_if_dispatched':5,'continuation_request_ordinal_if_dispatched':2}
(p/'INPUT_BINDING_REQ2.json').write_text(json.dumps(bindings,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'response1':b,'prepared2':bindings},indent=2))
