from pathlib import Path
import json,datetime
P=Path(__file__).resolve().parent
calls=sorted(P.glob('CALL_RECORD_REQ*.json'));done=sorted(P.glob('COMPLETION_REQ*.json'))
d={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'phase':'063/continuation_003','stage':'terminal_stage_20260921','stage_start':'2026-09-20T17:12:01Z','no_new_model_calls_after':'2026-09-21T00:12:01Z','hard_deadline':'2026-09-21T01:12:01Z','question':'Full planar finite-ball exclusion and exact all-order eigenfield continuation/support cost; actual fixed-template relocation follow-through','continuation_dispatched':len(calls),'continuation_completed':len(done),'stage_dispatched':4+len(calls),'stage_completed':4+len(done),'pending_requests':len(calls)-len(done),'original':'UNRESOLVED','backend':'UNVERIFIED','helpers':0}
(P/'PROGRESS.json').write_text(json.dumps(d,indent=2),encoding='utf8')
with (P/'PROGRESS_HISTORY.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(d)+'\n')
print(json.dumps(d))
