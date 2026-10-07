from pathlib import Path
import json,datetime
P=Path(__file__).resolve().parent
old=json.loads((P/'PROGRESS.json').read_text(encoding='utf8'))
if old.get('utc')=='2026-09-21T05:26:00Z':
    (P/'PROGRESS_INITIAL_TIMESTAMP_ERROR.json').write_text(json.dumps({'erroneous_initial':old,'explanation':'Initial timestamp was manually estimated and ahead of actual clock; corrected by system UTC, no mathematical or counter change.'},indent=2),encoding='utf8')
d={**old,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'question':'Full spectral correction rank and two-variable graded continuation; three-room actual-response budget obstruction','dispatched_requests':len(list(P.glob('CALL_RECORD_REQ*.json'))),'completed_requests':len(list(P.glob('COMPLETION_REQ*.json')))}
d['pending_requests']=d['dispatched_requests']-d['completed_requests']
(P/'PROGRESS.json').write_text(json.dumps(d,indent=2),encoding='utf8')
with (P/'PROGRESS_HISTORY.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(d)+'\n')
print(json.dumps(d))
