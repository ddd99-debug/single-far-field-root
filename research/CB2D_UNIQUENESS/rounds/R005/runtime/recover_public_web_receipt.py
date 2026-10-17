"""Recover only the supervisor's own visible web request/response, never reasoning."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R=Path(__file__).resolve().parent
log=Path(r'C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T10-55-26-01a142a2-c65a-7932-8fcb-cc05c5f7674b.jsonl')
needle='sound soft obstacle uniqueness single incident plane wave nested obstacles annulus eigenvalue monotonicity theorem'
calls={}
outputs={}
for raw in log.read_bytes().splitlines():
    try:
        event=json.loads(raw)
    except Exception:
        continue
    if event.get('type')!='response_item':
        continue
    p=event.get('payload',{})
    typ=p.get('type')
    visible=p.get('input',p.get('arguments',''))
    if typ in ['function_call','custom_tool_call'] and needle in visible and visible.strip().startswith('text(await tools.web__run('):
        calls[p['call_id']]={'timestamp':event.get('timestamp'),'type':typ,'call_id':p['call_id'],'name':p.get('name'),'visible_input':visible}
    elif typ in ['function_call_output','custom_tool_call_output'] and p.get('call_id') in calls:
        outputs[p['call_id']]={'timestamp':event.get('timestamp'),'type':typ,'call_id':p['call_id'],'visible_output':p.get('output')}
assert len(calls)==1, f'Expected one actual public call, found {len(calls)}'
key=next(iter(calls))
out={'recovered_at_utc':datetime.now(timezone.utc).isoformat(),
     'source':'Same current supervisor thread public tool call/input/output fields only; internal metadata omitted',
     'initial_recovery_attempt':'The first attempt searched function_call records only and found zero; the actual interface uses custom_tool_call. No fabricated response was written.',
     'request_saved_before_original_call':False,
     'actual_public_request_event':calls[key],
     'actual_public_response_event':outputs.get(key),
     'response_recovered':key in outputs,
     'scope':'Discovery only; no external theorem was imported. Earlier post-call scope receipt is preserved.'}
target=R/'SUPERVISOR_WEB_SCREEN_ACTUAL_RECOVERY.json'
assert not target.exists()
target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'response_recovered':out['response_recovered'], 'sha256':hashlib.sha256(target.read_bytes()).hexdigest(), 'bytes':target.stat().st_size}))
