from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
tag='SECOND_WAVE_003';paths=[]
def add(p):
 p=Path(p);assert p.is_file(),p;paths.append(p.relative_to(REPO).as_posix())
for stage in ['MAIN_002','C_003']:
 for p in (ROOT/'results/frozen'/stage).rglob('*'):
  if p.is_file():add(p)
 out=ROOT/'runtime/dispatches'/stage
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','PUBLIC_TOOL_CALLS_AUDIT.json','stderr.log','COMPLETION.json','FINAL.md']:add(out/name)
 add(ROOT/'runtime/owned'/f'{stage}.json')
for p in (ROOT/'reviews').rglob('*'):
 if p.is_file():add(p)
for p in (ROOT/'input/prompts').glob('*.md'):add(p)
for p in (ROOT/'runtime').glob('*.py'):add(p)
for name in ['COORDINATOR_READ_RECEIPT_004.json','COORDINATOR_READ_RECEIPT_005_FROZEN_CHECK.json','C_INPUT_DELIVERY_MAIN_002.json','C_INPUT_DELIVERY_COORDINATOR_002.json','MAIN_INPUT_DELIVERY_C_003.json','MAIN_INPUT_DELIVERY_COORDINATOR_002.json','C_004_LAUNCH.json']:add(ROOT/'runtime'/name)
for name in ['DISPATCH.json','PROMPT_MANIFEST.json','PROCESS.json']:add(ROOT/'runtime/dispatches/C_004'/name)
add(ROOT/'results/COORDINATOR_JOINT_CONTROL_IDENTITY_002.md')
for p in (ROOT/'delivery').glob('FIRST_WAVE_002*.json'):add(p)
sf=ROOT/'runtime'/f'{tag}_SELECTION.json'
with sf.open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted(set(paths)),'scope':'Completed original-main cross-attack and C003 actual nonleading reconstruction. C004 targeted reconstruction just launched; its outcome pending. Raw private session reasoning excluded.'},f,ensure_ascii=False,indent=2);f.write('\n')
add(sf);ref,changed=publish(tag,paths);report=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':report['all_equal']}))
