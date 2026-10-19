from pathlib import Path
import json
from publication import publish,readback
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
names=['.gitattributes','input/NEXT_TASK.md','input/ATTACHED_TASK.original.md','input/INPUT_BINDING.json','input/ADOPTED_SCOPE.md','runtime/RUN_CLOCK.json','runtime/ENTRY_TOOL_0.json','runtime/ENTRY_TOOL_1.json','runtime/ENTRY_BINDING_CHECK.json','runtime/ORIGINAL_PROJECT_BINDING_READ.json','runtime/ENTRY_OWNED_PROCESS_INVENTORY.json','runtime/GOAL_ACTIVATION_READBACK.json','runtime/WATCHDOG_ARMED.json']
ref,paths=publish('INPUT_FIXED_001',[(ROOT/p).relative_to(REPO).as_posix() for p in names])
r=readback('INPUT_FIXED_001',ref,paths)
print(json.dumps({'commit':ref,'files':len(paths),'all_equal':r['all_equal']}))
