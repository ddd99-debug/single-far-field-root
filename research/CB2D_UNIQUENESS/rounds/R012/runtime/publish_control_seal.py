from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];tag='CONTROL_SEAL_005';paths=[]
def add(p):
 p=Path(p);assert p.is_file(),p;paths.append(p.relative_to(REPO).as_posix())
state=json.loads((ROOT/'CONTROL_STATE.json').read_text(encoding='utf-8'))
assert state['goal_status']=='paused' and state['all_registered_own_processes_absent'] and not state['research_after_pause']
for name in ['CONTROL_STATE.json','CONTROL_AND_DELIVERY.md']:add(ROOT/name)
for p in (ROOT/'runtime').glob('*.json'):add(p)
for p in (ROOT/'runtime').glob('*.py'):add(p)
for folder in ['production_goal_rpc']:
 for p in (ROOT/'runtime'/folder).rglob('*'):
  if p.is_file():add(p)
for folder in (ROOT/'runtime').glob('pause_retry_*'):
 if folder.is_dir():
  for p in folder.rglob('*'):
   if p.is_file():add(p)
for p in (ROOT/'delivery').glob('*.json'):add(p)
sf=ROOT/'runtime'/f'{tag}_SELECTION.json'
with sf.open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted(set(paths)),'scope':'Actual same-Goal pause/readback, dispatch closure and own-process absence plus prior fixed-commit remote receipts. Archival only, no research or model review after pause. This seal cannot contain its own later readback; that last receipt is preserved locally.'},f,ensure_ascii=False,indent=2);f.write('\n')
add(sf);ref,changed=publish(tag,paths);report=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':report['all_equal']}))
