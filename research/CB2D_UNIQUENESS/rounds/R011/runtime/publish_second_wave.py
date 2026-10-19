from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];tag='SECOND_WAVE_003';paths=[]
def add(p):
 p=Path(p);assert p.is_file(),p;paths.append(p.relative_to(REPO).as_posix())
for stage in ['MAIN_002','C_002','R1_002']:
 assert (ROOT/'runtime/dispatches'/stage/'COMPLETION.json').is_file()
 for p in (ROOT/'results/frozen'/stage).rglob('*'):
  if p.is_file():add(p)
 out=ROOT/'runtime/dispatches'/stage
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','PUBLIC_TOOL_CALLS_AUDIT.json','stderr.log']:add(out/name)
 add(ROOT/'runtime/owned'/f'{stage}.json')
for stage in ['MAIN_001','A_001','B_001','C_001']:add(ROOT/'runtime/dispatches'/stage/'PUBLIC_TOOL_CALLS_AUDIT.json')
for p in (ROOT/'input').rglob('*'):
 if p.is_file():add(p)
for p in (ROOT/'results').glob('*'):
 if p.is_file():add(p)
for p in (ROOT/'runtime').glob('*.py'):add(p)
for name in ['PUBLIC_EVIDENCE_SCOPE.md','MAIN_INPUT_DELIVERY_C_002.json','MAIN_INPUT_DELIVERY_R1_002.json','MAIN_INPUT_DELIVERY_MAIN_002.json','MAIN_INPUT_DELIVERY_COORDINATOR_002.json','MAIN_003_LAUNCH.json','MAIN_003_CHILD_REGISTRATION_NOTE.json']:add(ROOT/'runtime'/name)
add(ROOT/'runtime/owned/MAIN_003_NATIVE_CHILD.json')
for p in (ROOT/'delivery').glob('FIRST_WAVE_002*.json'):add(p)
selection={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Completed second author wave and scoped R1; original-main final adjudication still in progress. No round completion or Goal pause claimed.','paths':sorted(set(paths))}
sf=ROOT/'runtime'/f'{tag}_SELECTION.json'
with sf.open('x',encoding='utf-8') as f:json.dump(selection,f,ensure_ascii=False,indent=2);f.write('\n')
add(sf)
ref,changed=publish(tag,paths);r=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':r['all_equal']}))
