from pathlib import Path
import json,hashlib,datetime
b=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_068')
raw=json.loads((b/'resp1_exposed_wrapper.json').read_text(encoding='utf-8'))
req=json.loads((b/'req1.json').read_text(encoding='utf-8'))
structured=raw['structuredContent']
assert structured['statement']==req['statement']
assert req['statement'].encode()==(b/'SUBMITTED_STATEMENT.md').read_bytes()
assert req['proof'].encode()==(b/'SUBMITTED_PROOF.md').read_bytes()
(b/'resp1_structured.json').write_text(json.dumps(structured,ensure_ascii=False,indent=2),encoding='utf-8')
texts=[]
for i,c in enumerate(raw.get('content',[])):
    if c.get('type')=='text':
        p=b/f'resp1_text_{i}.txt';p.write_bytes(c['text'].encode('utf-8'));texts.append(p.name)
        assert json.loads(c['text'])==structured
report=structured['verification_report']
(b/'RETURNED_REPORT_REQ1.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
def info(p):
    v=p.read_bytes();return {'file':p.name,'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()}
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'actual_complete_return_read_scoped_author_acceptance','verdict':structured['verdict'],'critical_errors':len(report['critical_errors']),'gaps':len(report['gaps']),'exact_returned_statement_matches_request':True,'request_strings_match_submitted_files':True,'exposed_text_and_structured_semantically_equal':True,'scope':'exact req1 A-C only','visibility':'All exposed wrapper/text/structured report read. No unexposed private transcript; serialized tool result is not represented as raw HTTP wire bytes.','bindings':[info(b/x) for x in ['req1.json','SUBMITTED_STATEMENT.md','SUBMITTED_PROOF.md','resp1_exposed_wrapper.json','resp1_structured.json','RETURNED_REPORT_REQ1.json']+texts]}
(b/'RETURN_BINDING_REQ1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
p=json.loads((b/'PROGRESS.json').read_text(encoding='utf-8'));p.update(utc=out['utc'],requests={'dispatched':1,'completed':1,'pending':0},in_flight=[],req1='correct 0/0; exact A-C accepted; extension unsubmitted')
(b/'PROGRESS.json').write_text(json.dumps(p,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
