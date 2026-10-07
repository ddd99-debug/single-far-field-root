from pathlib import Path
import json,hashlib,datetime,sys
P=Path(__file__).resolve().parent
n=int(sys.argv[1]);suffix='' if n==1 else '_REQ2'
w=json.loads((P/f'resp{n}_wrapper.json').read_text(encoding='utf8'))
texts=[v['text'] for v in w['content'] if v.get('type')=='text'];assert len(texts)==1
raw=texts[0].encode('utf8');r=json.loads(raw)
assert r==w['structuredContent']==json.loads((P/f'resp{n}_structured.json').read_text(encoding='utf8'))
s=(P/f'SUBMITTED_STATEMENT{suffix}.md').read_bytes();p=(P/f'SUBMITTED_PROOF{suffix}.md').read_bytes()
q=json.loads((P/f'req{n}.json').read_text(encoding='utf8'))
assert q['statement'].encode('utf8')==s==r['statement'].encode('utf8')
assert q['proof'].encode('utf8')==p
dest=P/f'resp{n}_text.exact_utf8.txt'
if dest.exists():assert dest.read_bytes()==raw
else:dest.write_bytes(raw)
patch=(P/f'resp{n}_text.patch.txt').read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
d={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'request':n,'statement_bytes':len(s),'proof_bytes':len(p),'statement_sha256':sha(s),'proof_sha256':sha(p),'exposed_text_bytes':len(raw),'exposed_text_sha256':sha(raw),'exact_request_and_return_statement':True,'wrapper_text_structured_equal':True,'patch_relation':'equal' if patch==raw else ('one added LF' if patch==raw+b'\n' else 'different; inspect'),'verdict':r['verdict'],'critical_errors':len(r['verification_report']['critical_errors']),'gaps':len(r['verification_report']['gaps']),'scope':'exact exposed native objects; no private transcript/raw HTTP claim'}
out=P/f'RESPONSE_BINDING_REQ{n}.json'
if out.exists():raise RuntimeError('Binding exists; preserve it')
out.write_text(json.dumps(d,indent=2),encoding='utf8');print(json.dumps(d))
