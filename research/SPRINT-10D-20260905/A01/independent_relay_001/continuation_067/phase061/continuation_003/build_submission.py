from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
s=(p/'S.md').read_text(encoding='utf-8')
proof=(p/'P_CORE.md').read_text(encoding='utf-8')
for name,text in [('P.md',proof),('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',proof)]:
 (p/name).write_bytes(text.encode('utf-8'))
request={'statement':s,'proof':proof}
(p/'req1.json').write_text(json.dumps(request,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
bind={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tool':'mcp__reasoning_agent__verify_proof_service','service':'existing independently configured Astra/ultra','backend':'UNVERIFIED','timeout_seconds_existing_unchanged':3600,'request_status':'prepared_not_dispatched','statement':{'path':'SUBMITTED_STATEMENT.md','bytes':len(s.encode()),'sha256':hashlib.sha256(s.encode()).hexdigest()},'proof':{'path':'SUBMITTED_PROOF.md','bytes':len(proof.encode()),'sha256':hashlib.sha256(proof.encode()).hexdigest()},'newline':'LF UTF8 without BOM','scope':'S(A-D), original UNRESOLVED; all carrying proof included; no old verdict premise'}
(p/'INPUT_BINDING.json').write_text(json.dumps(bind,indent=2)+'\n',encoding='utf-8')
print(json.dumps(bind,indent=2))
