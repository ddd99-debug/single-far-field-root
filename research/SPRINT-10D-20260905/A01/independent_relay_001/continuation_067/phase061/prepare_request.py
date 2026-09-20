from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
s=(p/'S.md').read_bytes()
proof=(p/'P_CORE.md').read_bytes()
for name,data in [('P.md',proof),('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',proof)]:
    target=p/name
    if target.exists(): raise RuntimeError('Refusing to overwrite frozen submission '+name)
    target.write_bytes(data)
req={'statement':s.decode('utf-8'),'proof':proof.decode('utf-8')}
(p/'req1.json').write_text(json.dumps(req,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
bind={name:{'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'crlf_count':data.count(b'\r\n')} for name,data in [('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',proof)]}
bind['prepared_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
bind['native_tool']='verify_proof_service'
bind['native_timeout_seconds_unchanged']=3600
bind['status']='prepared_not_yet_called'
(p/'INPUT_BINDING.json').write_text(json.dumps(bind,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(bind,indent=2))
