from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
files=[]
for folder in ['results/frozen/MAIN_001','results/frozen/A_001','results/frozen/B_001','results/frozen/C_001','results/coordinator','input/prompts','delivery']:
    files.extend((ROOT/folder).rglob('*'))
files.append(ROOT/'input/COORDINATOR_SOURCE_SCREEN_001.md')
for stage in ['MAIN_001','A_001','B_001','C_001']:
    files.extend(p for p in (R/'dispatches'/stage).iterdir() if p.name not in {'events.jsonl','stderr.log','LAST_PROGRESS.json'})
for stage in ['MAIN_002','A_002','B_002','C_REVIEW_002']:
    for name in ['ACTUAL_VISIBLE_PROMPT.md','DISPATCH.json','PROCESS.json','PROMPT_MANIFEST.json','VISIBLE_DISPATCH_AUDIT.json']:
        files.append(R/'dispatches'/stage/name)
for folder in ['sessions','owned']:
    files.extend((R/folder).glob('*.json'))
for name in ['prepare_second_stage.py','record_coordinator_reads_001.py','record_coordinator_reads_002.py','record_coordinator_reads_003.py','prepare_first_checkpoint.py','SECOND_STAGE_PREPARATION.json','SECOND_STAGE_LAUNCHES.json','HEALTH_METADATA_NOTE.md','ENTRY_INFLIGHT_SCOPE.md','LIVE_PROCESS_INVENTORY_001.json']:
    files.append(R/name)
files.extend(R.glob('INITIAL_INPUT_*.json'))
raw=[]
for stage in ['MAIN_001','A_001','B_001','C_001']:
    for name in ['events.jsonl','stderr.log']:
        p=R/'dispatches'/stage/name;b=p.read_bytes()
        raw.append({'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'disposition':'preserved locally; public event export separately archived, no private session reasoning exported'})
rp=ROOT/'delivery/FIRST_CHECKPOINT_LOCAL_RAW_INDEX.json'
rp.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':raw},indent=2)+'\n',encoding='utf-8')
files.append(rp)
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file()))
(R/'FIRST_CHECKPOINT_SELECTION.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':paths},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(paths)}))
