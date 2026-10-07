from pathlib import Path
import sys,json,hashlib,datetime
P=Path(__file__).resolve().parent
n=int(sys.argv[1]); suffix='' if n==1 else '_REQ2'
w=json.loads((P/f'resp{n}_wrapper.json').read_text(encoding='utf8'))
texts=[b['text'] for b in w['content'] if b.get('type')=='text']
assert len(texts)==1
b=texts[0].encode('utf8')
(P/f'resp{n}_text.exact_utf8.txt').write_bytes(b)
r=json.loads(b)
assert r==w['structuredContent']
assert r==json.loads((P/f'resp{n}_structured.json').read_text(encoding='utf8'))
s=(P/f'SUBMITTED_STATEMENT{suffix}.md').read_bytes()
p=(P/f'SUBMITTED_PROOF{suffix}.md').read_bytes()
req=json.loads((P/f'req{n}.json').read_text(encoding='utf8'))
assert req['statement'].encode('utf8')==s==r['statement'].encode('utf8')
assert req['proof'].encode('utf8')==p
oldtext=(P/f'resp{n}_text.exact.txt').read_bytes()
record={'bound_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'request':n,'statement_bytes':len(s),'statement_sha256':hashlib.sha256(s).hexdigest(),'proof_bytes':len(p),'proof_sha256':hashlib.sha256(p).hexdigest(),'exact_exposed_text_bytes':len(b),'exact_exposed_text_sha256':hashlib.sha256(b).hexdigest(),'returned_statement_byte_equal':True,'request_strings_byte_equal':True,'text_structured_wrapper_object_equal':True,'initial_patch_text_equal':oldtext==b,'initial_patch_text_relation':'equal' if oldtext==b else ('one appended LF' if oldtext==b+b'\n' else 'different; inspect'),'verdict':r.get('verdict'),'verification_report':r.get('verification_report'),'proof_binding_scope':'exact native tool input retained; no unexposed service prompt/raw HTTP claimed'}
(P/f'RESPONSE_BINDING_REQ{n}.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(record,ensure_ascii=False))
