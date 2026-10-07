from pathlib import Path
import json, hashlib, datetime

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'continuation_002'
def sha(b): return hashlib.sha256(b).hexdigest()
def put(p,b):
    assert not p.exists(), f'refusing overwrite: {p}'
    p.write_bytes(b)
def js(x): return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode('utf-8')

s=(HERE/'S.md').read_bytes()
core=(HERE/'P_CORE.md').read_bytes()
deps=[]
body=core
for filename,label in [('SUBMITTED_STATEMENT.md','OLD continuation002 A-E statement'),('SUBMITTED_PROOF.md','OLD continuation002 complete carrying proof and its complete parent appendices')]:
    path=BASE/filename
    b=path.read_bytes()
    deps.append({'path':str(path.relative_to(HERE.parents[4])),'bytes':len(b),'sha256':sha(b),'status':'carrying exact proof text; verdict not a premise'})
    body+=('\n\n---\n# FROZEN DEPENDENCY: '+label+'\n\n').encode('utf-8')+b
put(HERE/'P.md',body)
put(HERE/'SUBMITTED_STATEMENT.md',s)
put(HERE/'SUBMITTED_PROOF.md',body)
request={'statement':s.decode('utf-8'),'proof':body.decode('utf-8')}
put(HERE/'req1.json',js(request))
put(HERE/'INPUT_BINDING_REQ1.json',js({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'statement':{'bytes':len(s),'sha256':sha(s)},'proof':{'bytes':len(body),'sha256':sha(body)},'dependencies':deps,'encoding':'UTF-8 decoded directly from bytes, no newline normalization','native_tool':'verify_proof_service','configured_timeout_seconds':3600,'mathematical_configuration':'gpt-6-astra/ultra','hidden_backend':'UNVERIFIED','status':'PREPARED_NOT_DISPATCHED','continuation_request_ordinal':1,'stage_completed_requests_baseline':4}))
print(json.dumps({'statement_bytes':len(s),'proof_bytes':len(body),'statement_sha256':sha(s),'proof_sha256':sha(body),'dependencies':deps},ensure_ascii=False))
