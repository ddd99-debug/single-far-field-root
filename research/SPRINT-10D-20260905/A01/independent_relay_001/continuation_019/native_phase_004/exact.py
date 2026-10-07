"""Extract byte-exact proof strings from ACTUAL native requests, preserving old renditions."""
from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith(chr(92)*2+'?'+chr(92)):p=Path(chr(92)*2+'?'+chr(92)+str(p))
rows=[]
for n in [1,2,4]:
 req=json.loads((p/f'req{n}.json').read_text(encoding='utf-8'))
 raw=req['proof'].encode('utf-8');dest=p/f'p{n}sent.md';assert not dest.exists()
 dest.write_bytes(raw)
 old=(p/f'proof{n}.md').read_bytes()
 rows.append({'request':f'req{n}.json','exact_proof':dest.name,'request_proof_sha256':hashlib.sha256(raw).hexdigest(),'exact_proof_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'preserved_rendition':f'proof{n}.md','rendition_sha256':hashlib.sha256(old).hexdigest(),'rendition_CRCRLF_count':old.count(b'\r\r\n'),'request_proof_CRCRLF_count':raw.count(b'\r\r\n')})
(p/'exact.json').write_text(json.dumps({'cause':'pack2/pack4 decoded CRLF source bytes and Path.write_text applied Windows newline translation again in proof markdown renditions. Native request JSON preserved the original proof string exactly. Original renditions, requests and responses remain unchanged. New pNsent.md files use write_bytes and match the actual request proof strings byte for byte.','files':rows},indent=2),encoding='utf-8')
print(json.dumps(rows,indent=2))
