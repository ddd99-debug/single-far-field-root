from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]; M=A/'native/generation/results/c143'; O=M/'ops_continuation_005'
O.mkdir(exist_ok=False)
src=A/'ACTUAL_CONTINUATION_PROMPT_005.txt'; b=src.read_bytes()
(O/'ACTUAL_PROMPT.txt').write_bytes(b)
rows=[json.loads(x) for x in (A/'runtime/controller_recovery_004/START_RETURNS.jsonl').read_text(encoding='utf8').splitlines() if x.strip()]
r=[x for x in rows if x.get('prompt_file')==src.name][-1]
assert r['prompt_sha256']==hashlib.sha256(b).hexdigest()
record={'at':datetime.now(timezone.utc).isoformat(),'original_path':str(src),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'actual_start':r,'same_activation':True,'new_Goal':False,'new_native_author':False,'new_T0':False,'actual_request':'gpt-6-astra/ultra/priority','backend_attestation':'UNKNOWN','purpose':'one focused actual quartic loop test after007, retain reserve and closeout'}
(O/'BINDING.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'prompt_sha256':record['sha256'],'turn_id':r['turn']['id'],'actual_start':r['at']}))

