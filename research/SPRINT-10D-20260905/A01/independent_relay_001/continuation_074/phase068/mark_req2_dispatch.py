from pathlib import Path
import json,datetime
b=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_068');t=datetime.datetime.now(datetime.timezone.utc).isoformat()
p=json.loads((b/'PROGRESS.json').read_text(encoding='utf-8'))
p.update(utc=t,question='Fresh general closed-contact transport, balanced-family exclusion and joint actual-response neighborhood',first_open_arrow='Full original physical matching for configurations satisfying or avoiding the proved contact restrictions',requests={'dispatched':2,'completed':1,'pending':1},in_flight=['native verify_proof_service req2'],req1='correct 0/0; A-C accepted',req2='dispatch imminent; no acceptance')
(b/'PROGRESS.json').write_text(json.dumps(p,indent=2),encoding='utf-8')
(b/'REQ2_DISPATCH.json').write_text(json.dumps({'utc_immediately_before_call':t,'tool':'native verify_proof_service','timeout_seconds':3600,'input':'req2.json','binding':'REQUEST_BINDING_REQ2_PREPARED.json','status':'dispatch_imminent'},indent=2),encoding='utf-8')
print(t)
