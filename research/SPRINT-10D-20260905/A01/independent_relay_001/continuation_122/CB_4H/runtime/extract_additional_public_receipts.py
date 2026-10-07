from pathlib import Path
import json,hashlib,re
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1];P=A.parents[1]/'continuation_097/native/generation/results/c018_topology/T027'
rows=[]
for rel in ('authors/B1/PUBLIC_RETRIEVAL_001.json','authors/B1/PUBLIC_RETRIEVAL_002.json','authors/B2/PUBLIC_RETRIEVAL_004.json'):
 f=P/rel;b=f.read_bytes();v=json.loads(b);r=v['response'];rb=(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False)).encode()
 rows.append({'source':rel,'source_bytes':len(b),'source_sha256':hashlib.sha256(b).hexdigest(),
  'captured_request_fields':v.get('request',{'queries_as_recorded':v.get('queries'),'other_call_parameters':'NOT_CAPTURED'}),
  'request_scope':'Exact values present in the original saved record; missing call fields are not reconstructed',
  'response_value_utf8_bytes':len(rb),'response_value_utf8_sha256':hashlib.sha256(rb).hexdigest(),
  'public_urls':sorted(set(re.findall(r'https?://[^\s<>\"\\)]+',rb.decode()))),
  'raw_payload':'LOCAL_ONLY; not carrying proof'})
out=A/'PUBLIC_RETRIEVAL_RECEIPTS_EXTRA.json';assert not out.exists()
out.write_text(json.dumps({'schema':'c122-public-retrieval-additional-receipts-v1','at':datetime.now(timezone.utc).isoformat(),'records':rows,'new_external_calls':0},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'additional_records':len(rows),'new_calls':0,'raw_payloads_exported':False}))

