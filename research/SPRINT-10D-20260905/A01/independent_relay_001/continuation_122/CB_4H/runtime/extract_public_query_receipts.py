from pathlib import Path
import hashlib,json,re
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1]
P=A.parents[1]/'continuation_097/native/generation/results/c018_topology/T027'
rows=[]
for role,name,requestname in [
 ('A1','003_PUBLIC_QUERY_RESPONSE.json','003_PUBLIC_QUERY_REQUEST.json'),
 ('A2','003_PUBLIC_QUERY_RESPONSE.json','003_PUBLIC_QUERY_REQUEST.json'),
 ('C1','003_PUBLIC_QUERY_001.json',None),
 ('C2','005_PUBLIC_QUERY_001.json',None)]:
 f=P/'authors'/role/name; b=f.read_bytes();v=json.loads(b)
 if requestname:
  rq=f.with_name(requestname);q=json.loads(rq.read_bytes());response=v
  rsource=rq.relative_to(P).as_posix();qhash=hashlib.sha256(rq.read_bytes()).hexdigest()
 else:
  key='query' if role=='C2' else 'request'
  assert key in v
  q=v[key];response=v['response'];rsource=f.relative_to(P).as_posix();qhash=None
 rb=(response if isinstance(response,str) else json.dumps(response,ensure_ascii=False)).encode('utf-8')
 urls=sorted(set(re.findall(r'https?://[^\s<>\"\\)]+',rb.decode('utf-8'))))
 rows.append({'role':role,'source':f.relative_to(P).as_posix(),'source_bytes':len(b),
   'source_sha256':hashlib.sha256(b).hexdigest(),'exact_request_values':q,
   'request_source':rsource,'request_source_sha256':qhash,
   'response_value_utf8_sha256':hashlib.sha256(rb).hexdigest(),
   'response_value_utf8_bytes':len(rb),'public_urls':urls,
   'raw_retrieved_text':'LOCAL_ONLY; retrieval is not proof-level reading or endorsement',
   'extraction':'Exact JSON fields from actual saved call records, not reconstructed from results'})
out=A/'PUBLIC_QUERY_RECEIPTS.json'
assert not out.exists()
out.write_text(json.dumps({'schema':'c122-public-query-receipts-v1','at':datetime.now(timezone.utc).isoformat(),'queries':rows,'new_external_calls':0},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'actual_query_records':len(rows),'new_searches':0,'raw_excerpts_exported':False}))
