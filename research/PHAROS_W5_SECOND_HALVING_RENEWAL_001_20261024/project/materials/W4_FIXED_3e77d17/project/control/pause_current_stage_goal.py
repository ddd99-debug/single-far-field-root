"""Administrative native pause through the already supplied exact-project stop API.

No model request, mathematical computation, DB mutation, or other-project access.
Run only after the authorized stage stop event and PAUSE_READY receipt exist.
"""
import importlib.util
import json
from pathlib import Path

project = Path('/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024')
control = project / 'control'
ready = json.loads((control / 'PAUSE_READY.json').read_text())
assert ready['project'] == project.name
assert ready['stage'] == 'PHAROS_W4_ACTUAL_HALVING_BUDGET_001'
assert ready['authorized_stop_event']
source = Path('/home/ddd/src/Pharos/runtime/ops/w4-launch-20261024T102121Z/stage_control.py')
spec = importlib.util.spec_from_file_location('w4_authorized_stage_control', source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
result = module.pause_goals()
receipt = {'project': project.name, 'stage': ready['stage'], 'at_utc': module.now(),
           'native_pause': result, 'no_model_request': True,
           'native_api_only': True, 'source': str(source)}
module.dump(control / 'MAIN_NATIVE_PAUSE.json', receipt)
print(json.dumps(receipt, ensure_ascii=False))
