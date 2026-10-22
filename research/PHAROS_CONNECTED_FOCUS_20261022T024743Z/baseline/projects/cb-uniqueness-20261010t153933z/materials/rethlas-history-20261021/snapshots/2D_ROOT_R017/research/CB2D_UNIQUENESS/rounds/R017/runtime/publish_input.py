from pathlib import Path
from publication import publish,readback
import json
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];R=ROOT/'runtime'
assert not (ROOT/'delivery/INPUT_FIXED_001_PUBLICATION.json').exists()
paths=[ROOT/n for n in ['.gitattributes','TASK.md','MATH_TARGETS.md','SOURCE_MAP.json','MANIFEST.json','input/USER_REQUEST.md','input/INPUT_BINDING.json']]
paths+=list((ROOT/'input/references').glob('*.md'))
paths+=list(R.glob('*.py'))
for n in ['RUN_CLOCK.json','FIXED_TASK_VERIFICATION.json','BRANCH_CREATION.json','POST_SWITCH_PROTECTION.json','ORIGINAL_PROJECT_BINDING_READ.json','ENTRY_OWNED_PROCESS_INVENTORY.json','ENTRY_BINDING_CHECK.json','ENVIRONMENT_READONLY.json','HEALTH_COMPLETION_001.json','FIXED_HISTORY_MANIFEST.json','PROTOCOL_GENERATION.json','WATCHDOG_LAUNCH.json','WATCHDOG_ARMED.json','GOAL_ACTIVATION_READBACK.json','protocol/v2/ThreadGoalSetParams.json','control_probe_read/READ_RESULTS.json']:
 paths.append(R/n)
ref,changed=publish('INPUT_FIXED_001',[p.relative_to(REPO).as_posix() for p in paths]);rb=readback('INPUT_FIXED_001',ref,changed)
print(json.dumps({'commit':ref,'files':len(changed),'all_equal':rb['all_equal']}))
