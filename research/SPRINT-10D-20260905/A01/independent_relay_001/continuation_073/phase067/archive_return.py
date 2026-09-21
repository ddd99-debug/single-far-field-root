from pathlib import Path
import json, hashlib, shutil
from datetime import datetime, timezone
p=Path(__file__).resolve().parent
r=json.loads((p/'resp1_wrapper.json').read_text(encoding='utf-8'))
q=json.loads((p/'req1.json').read_text(encoding='utf-8'))
text='\n'.join(x['text'] for x in r['content'] if x['type']=='text')
obj=json.loads(text)
assert obj==r['structuredContent']
assert obj['statement']==q['statement']
assert q['statement']==(p/'SUBMITTED_STATEMENT.md').read_bytes().decode('utf-8')
assert q['proof']==(p/'SUBMITTED_PROOF.md').read_bytes().decode('utf-8')
old=p/'resp1_text.txt'
if not (p/'resp1_text_patch.txt').exists(): shutil.copyfile(old,p/'resp1_text_patch.txt')
old.write_bytes(text.encode('utf-8'))
status={'utc':datetime.now(timezone.utc).isoformat(),'verdict':obj['verdict'],'critical_errors':obj['verification_report']['critical_errors'],'gaps':obj['verification_report']['gaps'],'statement_exact_match':True,'request_strings_match_submitted_bytes':True,'exposed_text_parses_to_structured':True,'wrapper_scope':'JSON serialization of actual exposed MCP object, not raw HTTP or private service archive','text_representation':'resp1_text.txt exactly the exposed text string UTF8, without added newline; initial apply_patch representation preserved separately','files':{}}
for name in ['req1.json','SUBMITTED_STATEMENT.md','SUBMITTED_PROOF.md','resp1_wrapper.json','resp1_text.txt','resp1_text_patch.txt','resp1_structured.json']:
 b=(p/name).read_bytes();status['files'][name]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'CRLF':b.count(b'\r\n')}
(p/'RETURN_BINDING.json').write_text(json.dumps(status,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
progress=json.loads((p/'PROGRESS.json').read_text(encoding='utf-8'))
progress.update(utc=status['utc'],question='Complete exposed correct return inspected; final hostile scope and terminal follow-through review',requests={'dispatched':1,'completed':1,'pending':0},in_flight=[],accepted_scope='Exact req1 S(A-D) only')
(p/'PROGRESS.json').write_text(json.dumps(progress,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(status,indent=2))
