from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1]; REPO=ROOT.parents[3]
tag='FIRST_WAVE_002'
paths=[]
def add(p):
    p=Path(p)
    assert p.is_file(),p
    paths.append(p.relative_to(REPO).as_posix())
for p in (ROOT/'input').rglob('*'):
    if p.is_file():add(p)
for p in (ROOT/'results/frozen').rglob('*'):
    if p.is_file() and p.relative_to(ROOT/'results/frozen').parts[0] in {'MAIN_001','A_001','B_001','C_001'}:add(p)
for name in ['ENTRY_SCOPE_AND_SOURCE_AUDIT.md','COORDINATOR_PHASE_CUT_001.md']:
    add(ROOT/'results'/name)
for p in (ROOT/'runtime').glob('*.py'):add(p)
for name in ['RUN_CLOCK.json','ACTIVATION_BINDING.json','ENTRY_BINDING_CHECK.json','ENTRY_OWNED_PROCESS_INVENTORY.json','ORIGINAL_PROJECT_BINDING_READ.json','INPUT_VERIFICATION.json','ENVIRONMENT_READONLY.json','HEALTH_COMPLETION_001.json','HEALTH_SCOPE_NOTE.md','NATIVE_PREPARATION.json','FIRST_WAVE_LAUNCH.json','GOAL_ACTIVATION_READBACK.json','GOAL_TOOL_ACTIVE_READBACK.json','WATCHDOG_ARMED.json','WATCHDOG_LAUNCH.json','PROTECTED_ENTRY_BASELINE.json','BRANCH_REQUEST.json','BRANCH_RETURN.json','MAIN_INPUT_DELIVERY_A_001.json','MAIN_INPUT_DELIVERY_B_001.json','MAIN_INPUT_DELIVERY_C_001.json','R1_PREPARATION.json','R1_002_LAUNCH.json','MAIN_002_LAUNCH.json','C_002_LAUNCH.json','C_002_INBOX_DELIVERY.json']:
    add(ROOT/'runtime'/name)
for stage in ['MAIN_001','A_001','B_001','C_001']:
    out=ROOT/'runtime/dispatches'/stage
    for name in ['DISPATCH.json','PROMPT_MANIFEST.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','stderr.log']:
        add(out/name)
    add(ROOT/'runtime/owned'/f'{stage}.json')
for p in (ROOT/'delivery').glob('INPUT_FIXED_001*.json'):add(p)
selection={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted(set(paths)),'scope':'First completed native author wave; scoped review and second-wave mathematics remain pending. Private native reasoning logs are local-only and excluded.'}
selection_file=ROOT/'runtime'/f'{tag}_SELECTION.json'
assert not selection_file.exists(),'Never repeat publication intent'
selection_file.write_text(json.dumps(selection,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
add(selection_file)
ref,changed=publish(tag,paths)
report=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':report['all_equal']}))
