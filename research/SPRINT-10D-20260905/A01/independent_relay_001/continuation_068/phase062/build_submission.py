from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,urllib.request

root=Path(__file__).resolve().parent
old=root.parent/'phase_061'/'continuation_003'
sha=lambda b:hashlib.sha256(b).hexdigest()
stmt_old=(old/'SUBMITTED_STATEMENT_REQ2.md').read_bytes()
proof_old=(old/'SUBMITTED_PROOF_REQ2.md').read_bytes()
assert sha(stmt_old)=='fd021720faf12c0c26214612b63a41f56b5359bd0822c63b0eadd50ffa5facec'
assert sha(proof_old)=='4a1fd659ece98c32cb5bcb7fe655b7c6baa1f94b0322081b5f6c99f10b9bb820'
s=(root/'S.md').read_bytes()
p=(root/'P_CORE.md').read_bytes()+b'\n\n---\n\n# Dependency D: exact prior submitted A-E statement\n\n'+stmt_old+b'\n\n# Dependency D: exact prior submitted complete proof\n\n'+proof_old
for name,data in [('P.md',p),('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',p)]:
    target=root/name
    if target.exists():raise RuntimeError('Refusing to overwrite '+name)
    target.write_bytes(data)
request={'statement':s.decode('utf-8'),'proof':p.decode('utf-8')}
(root/'req1.json').write_text(json.dumps(request,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
now=datetime.now(timezone.utc).isoformat()
binding={'utc':now,'status':'prepared_not_dispatched','statement':{'file':'SUBMITTED_STATEMENT.md','bytes':len(s),'sha256':sha(s)},'proof':{'file':'SUBMITTED_PROOF.md','bytes':len(p),'sha256':sha(p)},'old_dependency_statement_bytes':len(stmt_old),'old_dependency_statement_sha256':sha(stmt_old),'old_dependency_proof_bytes':len(proof_old),'old_dependency_proof_sha256':sha(proof_old),'old_dependency_bytes_appended_exactly':True,'native_tool':'verify_proof_service','tool_timeout_seconds_unchanged':3600,'scope':'I-III supporting physical tests only; original UNRESOLVED'}
(root/'INPUT_BINDING_REQ1.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
health={'utc':now,'url':'http://127.0.0.1:8092/health','operation':'GET only'}
try:
    with urllib.request.urlopen(health['url'],timeout=10) as r:
        raw=r.read();health['status']=r.status
    (root/'VERIFIER_HEALTH_BODY.exact').write_bytes(raw)
    health['body_sha256']=sha(raw)
    try:health['body']=json.loads(raw.decode('utf-8'))
    except Exception:health['body_text']=raw.decode('utf-8',errors='replace')
except Exception as exc:health.update(error_type=type(exc).__name__,error=str(exc))
(root/'VERIFIER_HEALTH.json').write_text(json.dumps(health,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
progress=json.loads((root/'PROGRESS.json').read_text(encoding='utf-8'))
progress.update(utc=now,question='Mature I-III candidate frozen; next actual dispatch then global contour/control follow-through',in_flight_verification=None,new_stage_verifier_requests=0,candidate='SUBMITTED_STATEMENT.md + SUBMITTED_PROOF.md')
(root/'PROGRESS.json').write_text(json.dumps(progress,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'binding':binding,'health':health},ensure_ascii=True))
