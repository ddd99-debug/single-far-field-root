from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
old=p.parent/'phase_064'
core=(p/'P_CORE.md').read_bytes()
parts=[core,b'\n\n# APPENDIX A: Exact previous complete statement (dependencies only)\n\n',
 (old/'SUBMITTED_STATEMENT_REQ1.md').read_bytes(),
 b'\n\n# APPENDIX B: Exact previous complete proof (dependencies only)\n\n',
 (old/'SUBMITTED_PROOF_REQ1.md').read_bytes(),
 b'\n\n# APPENDIX C: Complete executed interval certificate source\n\n```python\n',
 (p/'pole_certificate_v2.py').read_bytes(),b'\n```\n\n# APPENDIX D: Exact executed interval output\n\n```json\n',
 (p/'pole_certificate_v2.json').read_bytes(),b'\n```\n']
proof=b''.join(parts)
(p/'P.md').write_bytes(proof)
(p/'SUBMITTED_STATEMENT.md').write_bytes((p/'S.md').read_bytes())
(p/'SUBMITTED_PROOF.md').write_bytes(proof)
req={'statement':(p/'SUBMITTED_STATEMENT.md').read_bytes().decode('utf8'),'proof':proof.decode('utf8')}
(p/'request1_actual.json').write_bytes(json.dumps(req,ensure_ascii=False,indent=2).encode('utf8'))
def rec(q):
 b=q.read_bytes();return {'path':str(q),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'CRLF':b.count(b'\r\n'),'LF':b.count(b'\n')}
d={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'FROZEN_PREPARED_NOT_YET_DISPATCHED','service':'native verify_proof_service','timeout_seconds':3600,'mathematical_configuration':'gpt-6-astra/ultra','backend_identity':'UNVERIFIED','statement':rec(p/'SUBMITTED_STATEMENT.md'),'proof':rec(p/'SUBMITTED_PROOF.md'),'request':rec(p/'request1_actual.json'),'dependencies':[rec(old/'SUBMITTED_STATEMENT_REQ1.md'),rec(old/'SUBMITTED_PROOF_REQ1.md'),rec(p/'pole_certificate_v2.py'),rec(p/'pole_certificate_v2.json')],'representation':'P preserves exact appended old bytes including their CRLF; new sections LF; decoded UTF8 request strings exactly match submitted files.'}
(p/'REQUEST_BINDING.json').write_bytes(json.dumps(d,ensure_ascii=False,indent=2).encode('utf8'))
print(json.dumps(d,ensure_ascii=False))
