from pathlib import Path
import json,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
files=[ROOT/x for x in ['.gitattributes','TASK.md','MATH_AND_SOURCES.md','MANIFEST.json']]
files+=list((ROOT/'input').rglob('*'))
for name in ['prepare_r009.py','prepare_native_r009.py','prepare_native_r009_v001_failed.py','prepare_prompts_001.py','prepare_initial_publication.py','publication.py','control_rpc.py','activate_existing_goal.py','production_watchdog.py','run_native.py','observe_native.py','progress.py','freeze_stage.py','deliver_stage_to_main.py','check_environment_readonly.py','record_health_completion_001.py','TASK_VERIFICATION.json','RUN_CLOCK.json','ACTIVATION_BINDING.json','BRANCH_REQUEST.json','BRANCH_RETURN.json','ENTRY_GIT_STATUS.txt','PROTECTED_ENTRY_BASELINE.json','INPUT_VERIFICATION.json','ENVIRONMENT_READONLY.json','HEALTH_COMPLETION_001.json','GOAL_ACTIVATION_READBACK.json','WATCHDOG_ARMED.json','WATCHDOG_LAUNCH.json','NATIVE_PREPARATION.json','NATIVE_MEMORY_CONTINUITY.json','PREPARATION_FIRST_FAILURE.json','INITIAL_PROMPTS_PREPARATION.json','INITIAL_NATIVE_LAUNCHES.json']:
 files.append(R/name)
for d in ['control_probe_read','activation_goal_rpc']:
 files+=list((R/d).rglob('*'))
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file()))
(R/'INITIAL_INPUT_SELECTION.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paths':paths},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(paths)}))
