from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];tag='MATH_FINAL_004';paths=[]
def add(p):
 p=Path(p);assert p.is_file(),p;paths.append(p.relative_to(REPO).as_posix())
for p in ROOT.iterdir():
 if p.is_file():add(p)
for p in (ROOT/'results').glob('*'):
 if p.is_file():add(p)
for p in (ROOT/'results/frozen/MAIN_003').rglob('*'):
 if p.is_file():add(p)
out=ROOT/'runtime/dispatches/MAIN_003'
for name in ['DISPATCH.json','PROMPT_MANIFEST.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','PUBLIC_TOOL_CALLS_AUDIT.json','stderr.log']:add(out/name)
add(ROOT/'runtime/owned/MAIN_003.json')
for p in (ROOT/'runtime').glob('*.py'):add(p)
for p in (ROOT/'delivery').glob('SECOND_WAVE_003*.json'):add(p)
for name in ['MATH_FINAL_004_FROZEN_AND_PROMPT_AUDIT.json','MATH_FINAL_004_EARLIER_STAGE_PRESERVATION.json']:add(ROOT/'delivery'/name)
sf=ROOT/'runtime'/f'{tag}_SELECTION.json'
with sf.open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Final bounded mathematical checkpoint, all native stages completed. Actual pause/readback follows publication; no advance control success claim.','paths':sorted(set(paths))},f,ensure_ascii=False,indent=2);f.write('\n')
add(sf)
ref,changed=publish(tag,paths);r=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':r['all_equal']}))
