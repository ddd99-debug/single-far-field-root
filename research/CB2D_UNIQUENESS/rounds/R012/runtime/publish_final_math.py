from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];tag='MATH_FINAL_004';paths=[]
def add(p):
 p=Path(p);assert p.is_file(),p;paths.append(p.relative_to(REPO).as_posix())
assert json.loads((ROOT/'DISPATCH_LEDGER.json').read_text(encoding='utf-8'))['all_ended']
assert '原 main 的最终裁决稿在其真实完成后追加登记' not in (ROOT/'PROOF_INVENTORY.md').read_text(encoding='utf-8')
for name in ['REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','CASE_COVERAGE.md','DECISION.md','RESUME.md','DISPATCH_LEDGER.json']:add(ROOT/name)
for p in (ROOT/'input').rglob('*'):
 if p.is_file():add(p)
for stage in ['C_004','MAIN_003']:
 for p in (ROOT/'results/frozen'/stage).rglob('*'):
  if p.is_file():add(p)
 for name in ['DISPATCH.json','PROMPT_MANIFEST.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','PUBLIC_TOOL_CALLS_AUDIT.json','stderr.log','COMPLETION.json','FINAL.md']:add(ROOT/'runtime/dispatches'/stage/name)
 add(ROOT/'runtime/owned'/f'{stage}.json')
for p in (ROOT/'reviews').rglob('*'):
 if p.is_file():add(p)
for p in (ROOT/'results').glob('*.md'):add(p)
for p in (ROOT/'runtime').glob('*.py'):add(p)
for p in (ROOT/'runtime').glob('*.json'):
 if p.name not in {'DISPATCH_GATE.json','PROGRESS_STATE.json','PROGRESS_CURSOR.json'}:add(p)
for role in ['generation','A','B','C']:
 add(ROOT/'native'/role/'AGENTS.md')
 for name in ['EXACT_INPUTS.json','PROJECT_BINDING.json','FAILURE_AND_PERSISTENCE_LIMITS.md','R012_INBOX_STATUS.json']:
  p=ROOT/'native'/role/'input'/name
  if p.is_file():add(p)
for p in (ROOT/'delivery').glob('*.json'):add(p)
sf=ROOT/'runtime'/f'{tag}_SELECTION.json'
with sf.open('x',encoding='utf-8') as f:json.dump({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted(set(paths)),'scope':'Final actual mathematical adjudication, scoped challenges, complete failed-route proofs, visible prompts and public native evidence. No private reasoning rollouts, no copied historical proof library. Actual pause remains a later separately verified control event.'},f,ensure_ascii=False,indent=2);f.write('\n')
add(sf);ref,changed=publish(tag,paths);report=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':report['all_equal']}))
