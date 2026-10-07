from pathlib import Path
import json,datetime
P=Path(__file__).resolve().parent
ncall=len(list(P.glob('CALL_RECORD_REQ*.json')))
ncomplete=len(list(P.glob('COMPLETION_REQ*.json')))
d={'phase':'063/continuation_002','stage':'terminal_stage_20260921','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage_start':'2026-09-20T17:12:01Z','no_new_model_calls_after':'2026-09-21T00:12:01Z','hard_deadline':'2026-09-21T01:12:01Z','question':'Actual spectral parity tests of finite asymmetric orbit-blocking aperture, after full angular/interaction threshold','continuation_dispatched':ncall,'continuation_completed':ncomplete,'stage_dispatched':2+ncall,'stage_completed':2+ncomplete,'pending_requests':ncall-ncomplete,'original':'UNRESOLVED','backend':'UNVERIFIED','helpers':0}
(P/'PROGRESS.json').write_text(json.dumps(d,indent=2),encoding='utf8')
with (P/'PROGRESS_HISTORY.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(d)+'\n')
print(json.dumps(d))
