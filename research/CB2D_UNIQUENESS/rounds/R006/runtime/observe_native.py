"""Observe only this resumed turn's interface metadata; never export protected text."""
import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent
G=R/'native/generation'
attempt=json.loads((R/'CURRENT_EXECUTION_ATTEMPT.json').read_text()) if (R/'CURRENT_EXECUTION_ATTEMPT.json').exists() else None
ACTIVE=R/attempt['relative_path'] if attempt else R
B=json.loads((R/'ACTIVATION_BINDING.json').read_text(encoding='utf-8'))
D=json.loads((ACTIVE/'NATIVE_MAIN_DISPATCH.json').read_text(encoding='utf-8'))
SESSION=Path(r'C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T11-01-49-01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.jsonl')
def clean(v):
    if isinstance(v,dict): return {k:clean(x) for k,x in v.items()}
    if isinstance(v,list): return [clean(x) for x in v]
    if isinstance(v,str):
        if v.startswith('gAAAA'): return {'provider_protected':True,'sha256':hashlib.sha256(v.encode()).hexdigest(),'cleartext_source':'pre-dispatch input/dispatch_NNN.md; protected payload not copied'}
        if v.startswith(('{','[')):
            try:return clean(json.loads(v))
            except ValueError:pass
    return v
calls={};rows=[]
with SESSION.open('rb') as f:
    f.seek(D['pre_resume_session_offset'])
    for raw in f:
        try:event=json.loads(raw)
        except ValueError:continue
        p=event.get('payload',{})
        name,namespace=p.get('name',''),p.get('namespace','')
        if namespace=='collaboration' or name.startswith('collaboration.'):
            cid=p.get('call_id');calls[cid]=name
            rows.append({'timestamp':event.get('timestamp'),'kind':'call','name':name,'call_id':cid,'arguments':clean(p.get('arguments',p.get('input','')))})
        elif p.get('call_id') in calls and p.get('type','').endswith('_output'):
            rows.append({'timestamp':event.get('timestamp'),'kind':'actual_return','name':calls[p['call_id']],'call_id':p['call_id'],'output':clean(p.get('output',''))})
out={'RUN_ID':B['RUN_ID'],'ACTIVATION_ID':B['ACTIVATION_ID'],'observed_at_utc':datetime.now(timezone.utc).isoformat(),'scope':'Only interface call/return metadata after this actual resumed dispatch; no reasoning records or encrypted payload exported','records':rows}
(R/'ROLE_LIFECYCLE_OBSERVED.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
children=[]
# Native rollout folders follow local creation date, while this round clock is
# UTC. Include the new local day, retaining the exact parent/cwd filter below.
session_folders=[SESSION.parent, SESSION.parent.parent/'17']
for f in (p for folder in session_folders if folder.exists() for p in folder.glob('*.jsonl')):
    with f.open('rb') as s:
        first=s.readline()
    try:meta=json.loads(first)
    except ValueError:continue
    p=meta.get('payload',{})
    source=p.get('source',{})
    sub=source.get('subagent',{}) if isinstance(source,dict) else {}
    spawned=sub.get('thread_spawn',{}) if isinstance(sub,dict) else {}
    parent=spawned.get('parent_thread_id') if isinstance(spawned,dict) else None
    if parent!=B['RUN_ID'] or Path(p.get('cwd','')).resolve()!=G.resolve():continue
    contexts=[];lifecycle=[]
    with f.open('rb') as s:
        for raw in s:
            try:e=json.loads(raw)
            except ValueError:continue
            if e.get('type')=='turn_context':
                c=e.get('payload',{})
                contexts.append({'timestamp':e.get('timestamp'),'turn_id':c.get('turn_id'),'model':c.get('model'),'effort':c.get('effort')})
            elif e.get('type')=='event_msg' and e.get('payload',{}).get('type') in {'task_started','task_complete','turn_aborted'}:
                lifecycle.append({'timestamp':e.get('timestamp'),'event_type':e['payload']['type'],'turn_id':e['payload'].get('turn_id')})
    children.append({'session_id':p.get('id'),'agent_path':spawned.get('agent_path'),'parent_thread_id':parent,'cwd':p.get('cwd'),'contexts':contexts,'lifecycle':lifecycle})
models={'RUN_ID':B['RUN_ID'],'ACTIVATION_ID':B['ACTIVATION_ID'],'observed_at_utc':datetime.now(timezone.utc).isoformat(),'evidence':'Actual local native session_meta/turn_context; not server weights attestation','children':children}
(R/'CHILD_MODEL_RECEIPTS.json').write_text(json.dumps(models,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Once the native packet stops, preserve its snapshot and publish the final
# supervisor observation separately; do not invalidate native frozen hashes.
if not (ACTIVE/'NATIVE_PROCESS_STOP.json').exists():
    (G/'runtime/CHILD_MODEL_RECEIPTS.json').write_bytes((R/'CHILD_MODEL_RECEIPTS.json').read_bytes())
print(json.dumps({'interface_records':len(rows),'children':[{'agent_path':c['agent_path'],'session_id':c['session_id'],'latest_context':c['contexts'][-1] if c['contexts'] else None,'last_lifecycle_event':c['lifecycle'][-1] if c['lifecycle'] else None} for c in children]},ensure_ascii=False))
