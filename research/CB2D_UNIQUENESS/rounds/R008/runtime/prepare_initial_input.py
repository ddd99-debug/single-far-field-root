from pathlib import Path
import json,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
paths=['input/NEXT_TASK.md','input/NEXT_TASK_BINDING.json','.gitattributes','runtime/RUN_CLOCK.json','runtime/ACTIVATION_BINDING.json','runtime/INPUT_VERIFICATION.json','runtime/ENVIRONMENT_READONLY.json','runtime/control_probe_read/READ_RESULTS.json','runtime/GOAL_ACTIVATION_READBACK.json','runtime/WATCHDOG_ARMED.json']
paths += ['input/prompts/'+x+'.md' for x in ['MAIN_001','A_001','B_001','C_001']]
paths += ['runtime/'+x for x in ['run_native.py','production_watchdog.py','control_rpc.py','publication.py','prepare_r008.py','prepare_native_r008.py','PREPARATION_FIRST_FAILURE.json']]
v={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':[(ROOT/x).relative_to(REPO).as_posix() for x in paths]}
assert all((REPO/x).is_file() for x in v['paths'])
(R/'INITIAL_INPUT_SELECTION.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')

