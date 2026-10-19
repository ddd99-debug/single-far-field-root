"""Add actual closure receipts only; no research or new dispatch."""
from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];tag='CONTROL_SEAL_005';paths=[]
def add(p):
 p=Path(p);assert p.is_file(),p;paths.append(p.relative_to(REPO).as_posix())
state=json.loads((ROOT/'CONTROL_STATE.json').read_text(encoding='utf-8'))
assert state['goal_status']=='paused' and not state['research_after_pause']
for name in ['CONTROL_STATE.json','CONTROL_AND_DELIVERY.md']:add(ROOT/name)
for pat in ['*.py','*.json','*_PATHS.txt']:
 for p in (ROOT/'runtime').glob(pat):add(p)
for name in ['production_goal_rpc','activation_goal_rpc','control_probe_read']:
 for p in (ROOT/'runtime'/name).iterdir():
  if p.is_file():add(p)
for p in (ROOT/'runtime/owned').glob('*.json'):add(p)
for name in ['WATCHDOG.stderr.log','WATCHDOG.stdout.log','PUBLIC_EVIDENCE_SCOPE.md','HEALTH_SCOPE_NOTE.md']:add(ROOT/'runtime'/name)
for p in (ROOT/'delivery').glob('*.json'):add(p)
sf=ROOT/'runtime'/f'{tag}_SELECTION.json'
with sf.open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Actual same-Goal pause/readbacks, own process absence, archival controls only after final mathematical delivery. Latest publication/readback receipts necessarily postdate this commit and stay local.','paths':sorted(set(paths))},f,ensure_ascii=False,indent=2);f.write('\n')
add(sf)
ref,changed=publish(tag,paths);r=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':r['all_equal'],'goal_remains_paused':state['goal_status']=='paused'}))
