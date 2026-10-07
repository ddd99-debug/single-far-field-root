from pathlib import Path
import json,hashlib,datetime,urllib.request
p=Path(__file__).resolve().parent
root=p.parents[3]
foundation=root/'results/c018_original/C018_NATIVE_LEAD_001/phase_039/F.md'
s=(p/'S.md').read_bytes()
core=(p/'P_CORE.md').read_bytes()
f=foundation.read_bytes()
proof=core+b'\n\n---\n# Exact complete outgoing foundation: phase039/F.md\n\n'+f
for name,data in [('P.md',proof),('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',proof)]:
    target=p/name
    if target.exists(): raise RuntimeError('Refusing to overwrite frozen request artifact: '+name)
    target.write_bytes(data)
request={'statement':s.decode('utf-8'),'proof':proof.decode('utf-8')}
(p/'req1.json').write_text(json.dumps(request,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
binding={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'prepared_not_dispatched','tool':'verify_proof_service','configured_timeout_seconds':3600,'files':{n:{'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest(),'CRLF':d.count(b'\r\n'),'LF':d.count(b'\n')} for n,d in [('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',proof),('P_CORE.md',core),('phase039/F.md',f)]},'transport':'JSON strings decode exact UTF8 file bytes; mixed LF/CRLF in appended old foundation preserved','scope':'S(A-D) only; original UNRESOLVED'}
(p/'REQUEST_BINDING_PRE.json').write_text(json.dumps(binding,ensure_ascii=False,indent=2),encoding='utf-8')
try:
    with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=15) as r: health=r.read()
    (p/'HEALTH_RAW.json').write_bytes(health)
    binding['observed_health']=json.loads(health)
except Exception as e: binding['health_error']=repr(e)
print(json.dumps(binding,ensure_ascii=False))
