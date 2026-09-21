from pathlib import Path
import json,datetime
P=Path(__file__).resolve().parent
d=json.loads((P/'PROGRESS.json').read_text(encoding='utf8'))
d.update(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question='Separate fresh check of exact Green spectral tangent and whole real-wall outgoing exclusion; final normal-matching repair tested',first_open_arrow='Solve full actual normal matching with one real wall motion, both shell phases and all common responses, at a physical geometry with controlled admissible endpoint',dispatched_requests=len(list(P.glob('CALL_RECORD_REQ*.json'))),completed_requests=len(list(P.glob('COMPLETION_REQ*.json'))))
d['pending_requests']=d['dispatched_requests']-d['completed_requests']
d['accepted_scopes_observed']=['request1 A-D']
d['request2_status']='pending' if not (P/'COMPLETION_REQ2.json').exists() else 'returned; see actual report and separate acceptance'
d['actual_outer_goal']='last staged observation paused; untouched'
d['numerical_campaigns']=0; d['formalization']='NOT_RUN'
(P/'PROGRESS.json').write_bytes(json.dumps(d,ensure_ascii=False,indent=2).encode('utf8'))
with (P/'PROGRESS_HISTORY.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(d,ensure_ascii=False)+'\n')
print(json.dumps(d,ensure_ascii=False))
