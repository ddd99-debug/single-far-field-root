"""Administrative W7 closeout: invoke the provided native pause implementation.

Run only after the authorized stage exit. This script neither starts research
nor requests shutdown/publication, and never writes a Goal database directly.
"""
from pathlib import Path
import datetime
import importlib.util
import json


def main():
    project = Path('/home/ddd/src/Pharos/runtime/projects/cb-w7-plus-q-20261026')
    implementation = Path('/home/ddd/src/Pharos/runtime/ops/w7-launch-20261026T103552Z/stage_control.py')
    spec = importlib.util.spec_from_file_location('w7_owned_stop_control', implementation)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.PROJECT.resolve() == project
    receipts = module.pause_goals()
    record = {
        'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'project': project.name,
        'stage': 'PHAROS_CB_W7_ACTUAL_PLUS_Q_COLLAR_001',
        'implementation': str(implementation),
        'native_api_only': True,
        'direct_goal_database_writes': False,
        'model_requests': 0,
        'receipts': receipts,
        'shutdown_requested_by_this_script': False,
    }
    destination = project / 'control/PAUSE_READY.json'
    temporary = destination.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
    temporary.replace(destination)
    print(json.dumps({'receipt': str(destination), 'native_pauses_read_back': len(receipts)}))


if __name__ == '__main__':
    main()
