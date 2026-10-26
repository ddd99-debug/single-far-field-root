"""Administrative delayed handoff so main can deliver its final status first."""
from pathlib import Path
import datetime
import json
import os
import time

PROJECT = Path('/home/ddd/src/Pharos/runtime/projects/cb-w7-plus-q-20261026')
CONTROL = PROJECT / 'control'
THREAD = '01a177cc-2fed-71e2-8229-b8d39dc4a95b'


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def write_json(path, value):
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    temporary.replace(path)


def main():
    pause = json.loads((CONTROL / 'PAUSE_READY.json').read_text())
    assert any(r['thread_id'] == THREAD and r['after']['goal']['status'] == 'paused'
               for r in pause['receipts']), 'Native pause readback is required.'
    request = json.loads((CONTROL / 'STOP_REQUEST_READY.json').read_text())
    assert request['stage'] == 'PHAROS_CB_W7_ACTUAL_PLUS_Q_COLLAR_001'
    assert request['project'] == PROJECT.name
    assert request['review_verdict'] == 'wrong' and request['review_calls'] == 1
    write_json(CONTROL / 'STOP_SCHEDULED.json', {
        'at_utc': now(), 'pid': os.getpid(), 'delay_seconds': 10,
        'native_goal_pause_read_back': True,
        'purpose': 'Allow final status delivery before exact-project guard stops main',
        'model_calls': 0, 'research_restarted': False,
        'shutdown_or_archive_success_claimed': False,
    })
    time.sleep(10)
    destination = CONTROL / 'STOP_REQUEST.json'
    if destination.exists():
        return
    request['requested_at_utc'] = now()
    request['request_writer_pid'] = os.getpid()
    write_json(destination, request)


if __name__ == '__main__':
    main()
