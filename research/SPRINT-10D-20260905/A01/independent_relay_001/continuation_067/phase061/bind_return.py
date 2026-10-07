from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
wrapper=json.loads((p/'resp1_exposed_wrapper.json').read_text(encoding='utf-8'))
texts=[x['text'] for x in wrapper['content'] if x['type']=='text']
assert len(texts)==1
text=texts[0]
obj=json.loads(text)
assert obj==wrapper['structuredContent']
req=json.loads((p/'req1.json').read_text(encoding='utf-8'))
s=(p/'SUBMITTED_STATEMENT.md').read_bytes()
proof=(p/'SUBMITTED_PROOF.md').read_bytes()
assert req['statement']==s.decode('utf-8')==obj['statement']
assert req['proof']==proof.decode('utf-8')
assert s==(p/'S.md').read_bytes()
assert proof==(p/'P.md').read_bytes()==(p/'P_CORE.md').read_bytes()
assert hashlib.sha256(s).hexdigest()=='54cf40745d1d1a12522a66d5bbd54eca6f73d3e8bf1196050ba20c5a7ba2120c'
assert hashlib.sha256(proof).hexdigest()=='940d080a09a0a342950c4e5f4fa97fdd72bd2e42077c26a36e240be23e5117da'
target=p/'resp1_exposed_text.txt'
if target.read_bytes()!=text.encode('utf-8'):
    framed=p/'resp1_exposed_text_initial_patch_framing.txt'
    if framed.exists(): raise RuntimeError('framing version already exists')
    target.rename(framed)
    target.write_bytes(text.encode('utf-8'))
binding={'statement_exact_match':True,'proof_request_exact_match':True,'submitted_files_unchanged':True,'returned_text_structured_equal':True,'returned_proof_echo':'not exposed; binding is to actual native call arguments, not an invented returned proof','actual_dispatch_utc':'2026-09-20 07:46:37 UTC','actual_return_utc':'2026-09-20 07:56:53 UTC','verdict':obj['verdict'],'critical_errors':len(obj['verification_report']['critical_errors']),'gaps':len(obj['verification_report']['gaps']),'response_provenance':'exact exposed tool text and structured object; wrapper JSON is a serialization, not raw HTTP','files':{}}
for name in ['SUBMITTED_STATEMENT.md','SUBMITTED_PROOF.md','req1.json','resp1_exposed_wrapper.json','resp1_exposed_text.txt','resp1_structured.json']:
    b=(p/name).read_bytes();binding['files'][name]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
(p/'RETURN_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(binding,indent=2))
