import hashlib,json,time,sys
from pathlib import Path
from datetime import datetime,timezone
sys.stdout.reconfigure(encoding='utf-8')
R=Path(__file__).resolve().parent
G=R/'native/generation'
attempt=json.loads((R/'CURRENT_EXECUTION_ATTEMPT.json').read_text()) if (R/'CURRENT_EXECUTION_ATTEMPT.json').exists() else None
ACTIVE=R/attempt['relative_path'] if attempt else R
statefile=R/'SUPERVISOR_MONITOR_CURSOR.json'
state=json.loads(statefile.read_text(encoding='utf-8')) if statefile.exists() else {'offset':0,'files':{}}
init='--init' in sys.argv
log=ACTIVE/'NATIVE_MAIN.events.jsonl'
messages=[]
if log.exists():
    with log.open('rb') as f:
        f.seek(min(state['offset'],log.stat().st_size))
        while line:=f.readline():
            if not line.endswith(b'\n'):break
            state['offset']=f.tell()
            try:e=json.loads(line)
            except Exception:continue
            item=e.get('item',{})
            if e.get('type')=='item.completed' and item.get('type')=='agent_message':messages.append(item['text'])
changed=[]
paths=[G/'SOURCE_REQUESTS.md',G/'runtime/SOURCE_REQUESTS.md',G/'runtime/PROGRESS.md',G/'runtime/STATUS.json']
result=G/'results/cb2d/CB2D-R001-20261016'
if result.exists():paths+=list(result.rglob('*.md'))
for p in paths:
    if not p.is_file():continue
    rel=str(p.relative_to(G)).replace('\\','/')
    stamp=p.stat().st_mtime_ns
    if state['files'].get(rel)!=stamp:
        state['files'][rel]=stamp
        changed.append({'file':rel,'bytes':p.stat().st_size})
    if p.is_relative_to(result) and '/packet/' not in rel and '/raw/' not in rel:
        data=p.read_bytes()
        if data:
            digest=hashlib.sha256(data).hexdigest()
            version_dir=R/'local_proof_versions'
            version_dir.mkdir(exist_ok=True)
            version=version_dir/(digest+'.md')
            observed_key=rel+'#'+digest
            observed=state.setdefault('proof_versions',[])
            if observed_key not in observed:
                if not version.exists():version.write_bytes(data)
                with (version_dir/'INDEX.jsonl').open('a',encoding='utf-8') as f:
                    f.write(json.dumps({'source':rel,'observed_at_utc':datetime.now(timezone.utc).isoformat(),'sha256':digest,'bytes':len(data),'snapshot':version.name,'status':'live observed version; not an independent approval'},ensure_ascii=False)+'\n')
                observed.append(observed_key)
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
visible_changed=[item for item in changed if '/packet/' not in item['file'] and '/addon_' not in item['file']]
out={'now_utc':datetime.now(timezone.utc).isoformat(),'elapsed_minutes':round((time.time()-clock['T0_unix'])/60,1),'remaining_minutes':round((clock['HARD_END_unix']-time.time())/60,1),'new_messages':[] if init else messages,'changed_files':[] if init else visible_changed,'changed_frozen_input_copies':0 if init else len(changed)-len(visible_changed),'native_finished':(ACTIVE/'NATIVE_PROCESS_STOP.json').exists()}
if (G/'runtime/STATUS.json').exists():
    status=json.loads((G/'runtime/STATUS.json').read_text(encoding='utf-8-sig'))
    if any(item['file']=='runtime/STATUS.json' for item in changed) or '--full' in sys.argv:
        out['status']=status
    else:out['phase']=status.get('phase')
statefile.write_text(json.dumps(state,ensure_ascii=False),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
