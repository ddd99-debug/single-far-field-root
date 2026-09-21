from pathlib import Path
import json,hashlib,datetime,sys
p=Path(__file__).resolve().parent;n=int(sys.argv[1])
w=json.loads((p/f'resp{n}_wrapper.json').read_bytes())
s=json.loads((p/f'resp{n}_structured.json').read_bytes())
assert w.get('structuredContent',s)==s
texts=[v['text'] for v in w.get('content',[]) if v.get('type')=='text']
for i,t in enumerate(texts):
 (p/f'resp{n}_textblock{i}_exact.txt').write_bytes(t.encode('utf8'))
 if i==0:assert json.loads(t)==s
sf=p/('SUBMITTED_STATEMENT.md' if n==1 else f'SUBMITTED_STATEMENT_REQ{n}.md')
pf=p/('SUBMITTED_PROOF.md' if n==1 else f'SUBMITTED_PROOF_REQ{n}.md')
req=json.loads((p/f'request{n}_actual.json').read_bytes())
assert req['statement'].encode('utf8')==sf.read_bytes()
assert req['proof'].encode('utf8')==pf.read_bytes()
assert s['statement'].encode('utf8')==sf.read_bytes()
def rec(q):
 b=q.read_bytes();return {'path':q.name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
t=datetime.datetime.now(datetime.timezone.utc).isoformat()
r={'observed_bound_utc':t,'request':n,'verdict':s.get('verdict'),'critical_errors':len(s.get('verification_report',{}).get('critical_errors',[])),'gaps':len(s.get('verification_report',{}).get('gaps',[])),'tool_isError':w.get('isError',False),'statement_return_equals_exact_input':True,'request_strings_equal_submitted_files':True,'text_object_equals_structured':True,'files':[rec(sf),rec(pf),rec(p/f'request{n}_actual.json'),rec(p/f'resp{n}_wrapper.json'),rec(p/f'resp{n}_structured.json')]+[rec(p/f'resp{n}_textblock{i}_exact.txt') for i in range(len(texts))],'provenance':'Exact exposed native tool object serialized as JSON; text blocks reconstructed byte-exact UTF8 from returned strings. No raw HTTP or private verifier transcript claimed.'}
(p/f'RETURN_BINDING_REQ{n}.json').write_bytes(json.dumps(r,indent=2).encode('utf8'))
d=json.loads((p/'PROGRESS.json').read_bytes());d.update(utc=t,dispatched_requests=n,completed_requests=n,pending_requests=0,requests_dispatched=n,requests_completed=n,requests_pending=0)
(p/'PROGRESS.json').write_bytes(json.dumps(d,indent=2).encode('utf8'))
with (p/'PROGRESS_HISTORY.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(d)+'\n')
print(json.dumps(r))
