"""Run only after saving the actual native return as resp1.json. Does not accept a theorem."""
from pathlib import Path
import json, hashlib, datetime

OUT=Path(__file__).resolve().parent
sha=lambda b: hashlib.sha256(b).hexdigest()
raw=(OUT/'resp1.json').read_bytes()
wrapper=json.loads(raw.decode('utf-8'))
req=json.loads((OUT/'req1.json').read_bytes().decode('utf-8'))
text_blocks=[x['text'] for x in wrapper.get('content',[]) if x.get('type')=='text']
parsed=[]
for n,text in enumerate(text_blocks):
    (OUT/f'resp1_text_{n:02d}.txt').write_bytes(text.encode('utf-8'))
    try: parsed.append(json.loads(text))
    except json.JSONDecodeError: pass
obj=wrapper.get('structuredContent')
if obj is None:
    if len(parsed)!=1: raise RuntimeError('No unique structured exposed return; inspect wrapper manually')
    obj=parsed[0]
(OUT/'resp1_structured.json').write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
report=obj.get('verification_report')
(OUT/'RETURNED_REPORT.json').write_bytes((json.dumps(report,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
stmt=obj.get('statement')
binding={
    'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'wrapper_file':'resp1.json','wrapper_sha256':sha(raw),
    'representation':'Exact exposed tool object serialized as UTF8 JSON; content text blocks separately preserved verbatim. Not a claim of raw HTTP transport bytes.',
    'text_parsed_equals_structured':[v==obj for v in parsed],
    'returned_statement_equals_request':stmt==req['statement'],
    'returned_statement_utf8_sha256':sha(stmt.encode('utf-8')) if isinstance(stmt,str) else None,
    'submitted_statement_utf8_sha256':sha(req['statement'].encode('utf-8')),
    'submitted_proof_utf8_sha256':sha(req['proof'].encode('utf-8')),
    'returned_proof_present':'proof' in obj,
    'returned_proof_equals_request':obj.get('proof')==req['proof'] if 'proof' in obj else None,
    'endpoint':obj.get('endpoint'),
    'verdict':obj.get('verdict'),
    'critical_errors':report.get('critical_errors') if isinstance(report,dict) else None,
    'gaps':report.get('gaps') if isinstance(report,dict) else None,
    'private_service_files_inspected':False,
    'hidden_backend':'UNVERIFIED',
    'author_acceptance':'NOT_DECIDED_BY_THIS_SCRIPT',
}
(OUT/'RESPONSE_BINDING.json').write_bytes((json.dumps(binding,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
print(json.dumps(binding,ensure_ascii=True,indent=2))
print('COMPLETE_EXPOSED_REPORT_SAVED_FOR_AUTHOR_READ')
