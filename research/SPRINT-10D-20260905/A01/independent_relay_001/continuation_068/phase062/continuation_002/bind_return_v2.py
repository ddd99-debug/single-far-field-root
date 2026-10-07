from pathlib import Path
import json,hashlib,sys,datetime
b=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_062/continuation_002')
n=int(sys.argv[1]); stem='resp'+str(n)
wrapper=json.loads((b/(stem+'_wrapper.json')).read_text(encoding='utf-8'))
texts=[x['text'] for x in wrapper.get('content',[]) if x.get('type')=='text']
if len(texts)!=1: raise RuntimeError('expected one exposed text block, inspect actual response')
text=texts[0]
(b/(stem+'_text.exact.txt')).write_bytes(text.encode('utf-8'))
obj=json.loads(text)
structured=wrapper.get('structuredContent')
if structured is not None and structured!=obj: raise RuntimeError('structured/text mismatch; preserve and inspect')
(b/(stem+'_structured.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
reqfile='req1.json' if n==1 else 'req2b.json'
req=json.loads((b/reqfile).read_text(encoding='utf-8'))
sn='SUBMITTED_STATEMENT.md' if n==1 else 'SUBMITTED_STATEMENT_REQ2b.md'
pn='SUBMITTED_PROOF.md' if n==1 else 'SUBMITTED_PROOF_REQ2b.md'
s=(b/sn).read_bytes(); p=(b/pn).read_bytes()
assert req['statement'].encode('utf-8')==s
assert req['proof'].encode('utf-8')==p
assert obj['statement'].encode('utf-8')==s
sha=lambda x:hashlib.sha256(x).hexdigest()
report=obj.get('verification_report',{})
binding={'bound_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'request_ordinal':n,'verdict':obj.get('verdict'),'critical_errors':len(report.get('critical_errors',[])),'gaps':len(report.get('gaps',[])),'statement_bytes':len(s),'statement_sha256':sha(s),'proof_bytes':len(p),'proof_sha256':sha(p),'request_strings_match_submitted_utf8':True,'returned_statement_matches_submitted_utf8':True,'text_json_equals_structured_object':structured==obj if structured is not None else 'no structuredContent exposed','exposed_text_bytes':len(text.encode()),'exposed_text_sha256':sha(text.encode()),'proof_echo_exposed':'proof' in obj,'raw_http_or_private_transcript_claim':False,'completed':True,'pending':False}
(b/('RESPONSE_BINDING_REQ'+str(n)+'.json')).write_text(json.dumps(binding,indent=2),encoding='utf-8',newline='\n')
print(json.dumps(binding,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
