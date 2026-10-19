from pathlib import Path
import json,datetime
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
tag='FIRST_WAVE_002';paths=[]
def add(p):
    p=Path(p);assert p.is_file(),p;paths.append(p.relative_to(REPO).as_posix())
for p in (ROOT/'input').rglob('*'):
    if p.is_file():add(p)
for stage in ['MAIN_001','A_001','B_002','C_002']:
    for p in (ROOT/'results/frozen'/stage).rglob('*'):
        if p.is_file():add(p)
for p in (ROOT/'results/interrupted').rglob('*'):
    if p.is_file():add(p)
for name in ['ENTRY_SCOPE_AND_CALIBRATION_001.md','COORDINATOR_LOCAL_TWO_PHASE_DIAGNOSTIC_001.md','COORDINATOR_ADJOINT_PAIRING_001.md','FIRST_WAVE_STATUS_001.md']:add(ROOT/'results'/name)
for p in (ROOT/'runtime').glob('*.py'):add(p)
for name in ['RUN_CLOCK.json','ACTIVATION_BINDING.json','ENTRY_BINDING_CHECK.json','ENTRY_OWNED_PROCESS_INVENTORY.json','ORIGINAL_PROJECT_BINDING_READ.json','FIXED_TASK_VERIFICATION.json','INPUT_VERIFICATION.json','ENVIRONMENT_READONLY.json','HEALTH_COMPLETION_001.json','NATIVE_PREPARATION.json','FIRST_WAVE_LAUNCH.json','GOAL_ACTIVATION_READBACK.json','GOAL_TOOL_ACTIVE_READBACK.json','WATCHDOG_ARMED.json','WATCHDOG_LAUNCH.json','PROTECTED_ENTRY_BASELINE.json','BRANCH_REQUEST.json','BRANCH_RETURN.json','PREPARATION_CHECKOUT_CORRECTION.json','PROTOCOL_GENERATION.json','MAIN_INPUT_DELIVERY_A_001.json','MAIN_INPUT_DELIVERY_B_002.json','MAIN_INPUT_DELIVERY_C_002.json','MAIN_INPUT_DELIVERY_COORDINATOR_001.json','C_INPUT_DELIVERY_MAIN_001.json','C_INPUT_DELIVERY_A_001.json','C_INPUT_DELIVERY_B_002.json','B_002_LAUNCH.json','C_002_LAUNCH.json','C_003_LAUNCH.json','MAIN_002_LAUNCH.json','COORDINATOR_READ_RECEIPT_002.json','COORDINATOR_READ_RECEIPT_003.json','NATIVE_PERSISTENCE_WARNINGS_001.json']:
    add(ROOT/'runtime'/name)
for folder in ['control_probe_read','activation_goal_rpc','INITIAL_CHECKOUT_TASK_BYTES']:
    for p in (ROOT/'runtime'/folder).rglob('*'):
        if p.is_file():add(p)
for p in (ROOT/'runtime').glob('ENTRY_TOOL_*.json'):add(p)
for stage in ['MAIN_001','A_001','B_001','C_001','B_002','C_002']:
    out=ROOT/'runtime/dispatches'/stage
    for name in ['DISPATCH.json','PROMPT_MANIFEST.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json','PUBLIC_OBSERVATION.json','PUBLIC_TOOL_CALLS_AUDIT.json','stderr.log']:add(out/name)
    endnames=['INTERRUPT_REQUEST.json','INTERRUPTION.json'] if stage in {'B_001','C_001'} else ['COMPLETION.json','FINAL.md']
    for name in endnames:add(out/name)
    add(ROOT/'runtime/owned'/f'{stage}.json')
for p in (ROOT/'delivery').glob('INPUT_FIXED_001*.json'):add(p)
selection={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':sorted(set(paths)),'scope':'First completed R012 author wave plus truthfully interrupted original B/C stages. MAIN002 cross-attack and C003 nonleading challenge ongoing, not accepted in advance. Raw private session reasoning is local-only and excluded.'}
sf=ROOT/'runtime'/f'{tag}_SELECTION.json'
with sf.open('x',encoding='utf-8') as f:json.dump(selection,f,ensure_ascii=False,indent=2);f.write('\n')
add(sf)
ref,changed=publish(tag,paths);report=readback(tag,ref,changed)
print(json.dumps({'tag':tag,'commit':ref,'files':len(changed),'all_equal':report['all_equal']}))
