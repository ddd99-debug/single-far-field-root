"""Read-only exact binding check for the published C090 mathematical packet.
Uses only the Python standard library; does not replay any proof service or solve PDEs.
"""
from pathlib import Path
import hashlib,json
A=Path(__file__).resolve().parent
P=A/'phase084'
sha=lambda b:hashlib.sha256(b).hexdigest()
scope=json.loads((A/'ROOT_SCOPE_CHECK.json').read_bytes())
req=json.loads((P/'req1.json').read_bytes())
wrapper=json.loads((P/'resp1_wrapper.json').read_bytes())
text=(P/'resp1_text.txt').read_text(encoding='utf-8')
resp=json.loads(text)
structured=json.loads((P/'resp1_structured.json').read_bytes())
assert wrapper['isError'] is False
assert wrapper['structuredContent']==structured==resp
assert wrapper['content'][0]['type']=='text' and wrapper['content'][0]['text']==text
for key,name in [('statement','SUBMITTED_STATEMENT_REQ1.md'),('proof','SUBMITTED_PROOF_REQ1.md')]:
 raw=(P/name).read_bytes()
 assert sha(raw)==scope['file_request_string_checks'][key]['raw_file_sha256']
 assert raw.decode('utf-8-sig')==req[key]
assert resp['statement']==req['statement']
assert resp['verdict']=='correct' and not resp['verification_report']['critical_errors'] and not resp['verification_report']['gaps']
binding=json.loads((P/'RETURN_BINDING_REQ1.json').read_bytes())
for name in ['resp1_wrapper.json','resp1_text.txt','resp1_structured.json']:
 assert sha((P/name).read_bytes())==binding[name+'_sha256']
assert sha((P/'req1.json').read_bytes())==binding['request_sha256']
for line in (A/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
 digest,name=line.split('  ',1)
 assert sha((A/name).read_bytes())==digest,name
print(json.dumps({'published_packet_exact':True,'actual_exposed_text_wrapper_structured_equal':True,
 'request_files_and_return_statement_exact':True,'fresh_verdict':resp['verdict'],
 'scope':'forward remainder only','original_conjecture':'UNRESOLVED','formalization':'NOT_FORMALIZED'},indent=2))
