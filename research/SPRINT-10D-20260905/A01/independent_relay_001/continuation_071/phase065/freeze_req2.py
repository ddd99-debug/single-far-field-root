from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
s=(p/'S_GENERAL_SECOND_ORDER.md').read_bytes()
proof=b''.join([(p/'P_GENERAL_SECOND_ORDER_CORE.md').read_bytes(),b'\n\n# COMPLETE DEPENDENCY: preceding exact statement, supplied scope only\n\n',(p/'SUBMITTED_STATEMENT.md').read_bytes(),b'\n\n# COMPLETE DEPENDENCY: preceding exact full proof and all foundations\n\n',(p/'SUBMITTED_PROOF.md').read_bytes()])
(p/'SUBMITTED_STATEMENT_REQ2.md').write_bytes(s)
(p/'SUBMITTED_PROOF_REQ2.md').write_bytes(proof)
req={'statement':s.decode('utf8'),'proof':proof.decode('utf8')}
(p/'request2_actual.json').write_bytes(json.dumps(req,ensure_ascii=False,indent=2).encode('utf8'))
def rec(q):
 b=q.read_bytes();return {'path':q.name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'CRLF':b.count(b'\r\n'),'LF':b.count(b'\n')}
r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PREPARED_NOT_DISPATCHED','request':2,'timeout_seconds':3600,'scope':'General-background actual three-radius second-order full-T correction only','files':[rec(p/'SUBMITTED_STATEMENT_REQ2.md'),rec(p/'SUBMITTED_PROOF_REQ2.md'),rec(p/'request2_actual.json')],'dependencies':[rec(p/'SUBMITTED_STATEMENT.md'),rec(p/'SUBMITTED_PROOF.md')],'configuration':'gpt-6-astra/ultra','effective_backend':'UNVERIFIED'}
(p/'REQUEST_BINDING_REQ2.json').write_bytes(json.dumps(r,indent=2).encode('utf8'));print(json.dumps(r))
