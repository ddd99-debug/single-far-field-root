#!/usr/bin/env python3
"""Invoke the existing exact-project, no-model native pause helper only.

Run by main after the stage event and completed evidence freeze. This does not
stop processes or publish anything. The deployment helper uses the supported
app-server goal API and checks its readback; it does not write a Goal database.
"""
from pathlib import Path
import runpy

PROJECT = Path('/home/ddd/src/Pharos/runtime/projects/cb-w5-second-halving-20261024')
OPS = Path('/home/ddd/src/Pharos/runtime/ops/w5-launch-20261024T131614Z/stage_control.py')

if __name__ == '__main__':
    assert Path.cwd().resolve() == PROJECT
    helper = runpy.run_path(str(OPS), run_name='w5_authorized_native_pause_helper')
    records = helper['pause_goals']()
    receipt = {
        'stage': 'PHAROS_W5_SECOND_HALVING_RENEWAL_001',
        'project': PROJECT.name,
        'at_utc': helper['now'](),
        'method': 'existing exact-project stage_control.pause_goals; supported native app-server API',
        'model_requests': 0,
        'database_writes': False,
        'records': records,
        'process_stop_or_archive_claimed': False,
    }
    helper['dump'](PROJECT / 'control/GOAL_PAUSED_READBACK.json', receipt)
    print('Native pause helper returned; receipt: control/GOAL_PAUSED_READBACK.json')
