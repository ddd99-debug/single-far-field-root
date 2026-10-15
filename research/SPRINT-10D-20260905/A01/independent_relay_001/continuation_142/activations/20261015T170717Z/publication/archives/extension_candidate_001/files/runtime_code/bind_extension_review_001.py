from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re
A=Path(__file__).resolve().parents[1];O=A/'native/generation/results/c142/extension/review_001'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
at=datetime.now(timezone.utc).isoformat()
meta=json.loads((O/'NATIVE_CALL_STARTED.json').read_bytes());rid=meta['native_run_id']
V=Path(meta['native_workspace'])/'results'/rid
raw=(O/'REQUEST.json').read_bytes();req=json.loads(raw)
logical=('Run_id: '+rid+'. Statement: '+req['statement']+'. Proof:\n'+req['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode('utf8')
actual=(V/'prompt.md').read_bytes()
assert actual in (logical,logical.replace(b'\n',b'\r\n'))
head=[]
with (V/'log.md').open(encoding='utf8',errors='replace') as f:
    for i,line in enumerate(f):
        if i>=35:break
        if re.match(r'^(started_at_utc:|command:|model:|provider:|reasoning effort:|session id:)',line):head.append(line.rstrip())
save(O/'NATIVE_REQUEST_BINDING.json',{'at':at,'native_run_id':rid,'request_sha256':sha(raw),'native_prompt_sha256':sha(actual),'exact_logical_match':actual==logical,'windows_newline_match':actual==logical.replace(b'\n',b'\r\n'),'selected_launch_metadata':head,'full_log_exported':False,'backend_attestation':'UNKNOWN','not_HTTP_response':True})
state='ACTUAL_RETURN_RECEIVED' if (O/'ACTUAL_RESPONSE.json').exists() else 'NATIVE_SUBMITTED_NO_RETURN_YET'
save(O/'INFLIGHT_STATE.json',{'at':at,'status':state,'native_run_id':rid,'request_sha256':sha(raw),'provider_cancellation':'UNKNOWN'})
if (O/'ACTUAL_RESPONSE.json').exists():
    response=json.loads((O/'ACTUAL_RESPONSE.json').read_bytes())
    report=response.get('verification_report',{})
    assert json.loads((V/'verification.json').read_bytes())==response
    save(O/'FINAL_PACKET_BINDING.json',{'at':at,'request_sha256':sha(raw),'verdict':response.get('verdict'),'critical_errors':report.get('critical_errors'),'gaps':report.get('gaps'),'files':[dict(row,current_sha256=sha((O.parent/row['file']).read_bytes()),unchanged=row['sha256']==sha((O.parent/row['file']).read_bytes())) for row in json.loads((O/'REQUEST_BINDING.json').read_bytes())['files']]})
print(json.dumps({'native_run_id':rid,'state':state,'metadata':head},ensure_ascii=False))
