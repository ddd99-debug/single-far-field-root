from pathlib import Path
import json,hashlib,sys
here=Path(__file__).resolve().parent
n=int(sys.argv[1])
suffix='' if n==1 else '_REQ2'
raw=(here/f'resp{n}_wrapper.json').read_bytes()
r=json.loads(raw.decode('utf-8'))
texts=[x['text'] for x in r.get('content',[]) if x.get('type')=='text']
assert len(texts)==1, 'preserve unexpected wrapper for review'
s=json.loads(texts[0])
if 'structuredContent' in r: assert s==r['structuredContent']
stmt=(here/f'SUBMITTED_STATEMENT{suffix}.md').read_bytes()
proof=(here/f'SUBMITTED_PROOF{suffix}.md').read_bytes()
req=json.loads((here/f'req{n}.json').read_bytes().decode('utf-8'))
assert req['statement'].encode('utf-8')==stmt
assert req['proof'].encode('utf-8')==proof
assert s['statement'].encode('utf-8')==stmt
def sha(b): return hashlib.sha256(b).hexdigest()
def put(name,b):
    p=here/name; assert not p.exists(), str(p); p.write_bytes(b)
text_bytes=texts[0].encode('utf-8')
put(f'resp{n}_text.exact.txt',text_bytes)
put(f'resp{n}_structured.json',(json.dumps(s,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
binding={'request':f'req{n}.json','statement_bytes':len(stmt),'statement_sha256':sha(stmt),'proof_bytes':len(proof),'proof_sha256':sha(proof),'returned_statement_exact_utf8_equal':True,'wrapper_structured_and_text_objects_equal':True if 'structuredContent' in r else 'not separately exposed','exposed_text_bytes':len(text_bytes),'exposed_text_sha256':sha(text_bytes),'verdict':s['verdict'],'critical_errors':s['verification_report']['critical_errors'],'gaps':s['verification_report']['gaps'],'raw_HTTP_or_private_transcript_claimed':False}
put(f'RESPONSE_BINDING_REQ{n}.json',(json.dumps(binding,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
print(json.dumps(binding,ensure_ascii=False))
