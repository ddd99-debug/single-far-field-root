"""A single non-model close of C144 after verified final math publication."""
from pathlib import Path
from datetime import datetime, timezone
import ctypes
from ctypes import wintypes
import hashlib
import json
import time
import sys

M = Path(__file__).resolve().parent
A = M.parents[3]
assert A.name == '20261016T111533Z'
R = A / 'runtime'
P = A / 'publication'
sys.path.insert(0, str(R))
from hard_stop_watchdog import process_time
now = lambda: datetime.now(timezone.utc).isoformat()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def save(p, v):
    assert not p.exists(), 'No overwrite: ' + str(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n', encoding='utf8')

reg = json.loads((R / 'ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight'] == 0
assert all(x['state'] in ('completed', 'stopped') for x in reg['roles'])
last = json.loads((P / 'LAST_PUBLICATION.json').read_bytes())
rbpath = Path(last['readback_file'])
assert rbpath.parent.name == 'final_001'
rb = json.loads(rbpath.read_bytes())
assert rb['remote_all_bytes_equal'] is True
assert (M / 'FINAL_RESULT.md').exists()
save(P / 'FINAL_ARCHIVE_DONE.json', {
    'at': now(), 'activation': reg['activation_id'], 'head': last['head'],
    'readback_file': str(rbpath), 'readback_sha256': sha(rbpath),
    'reason': 'Final mathematical bytes and actual native returns published and read back',
    'T_QN': 'UNRESOLVED', 'owned_model_roles_terminal': True,
    'no_new_model_calls': True, 'no_C145': True})
save(R / 'WATCHDOG_CLOSE.json', {
    'at': now(), 'activation_id': reg['activation_id'],
    'reason': 'Safe early close after route029, actual author/reviewer exit, final math archive and full remote readback',
    'all_registered_roles_terminal': True, 'no_future_dispatch': True})

closed = [R / 'watchdog/CLOSED.json', R / 'deadline_archive/CLOSED.json',
          R / 'resource_stop_relay/CLOSED.json']
end = time.monotonic() + 30
while time.monotonic() < end and not all(p.exists() for p in closed):
    time.sleep(.5)
assert all(p.exists() for p in closed), 'Some non-model close state remains UNKNOWN'
k = ctypes.WinDLL('kernel32', use_last_error=True)
k.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
k.OpenProcess.restype = wintypes.HANDLE
k.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
k.CloseHandle.argtypes = [wintypes.HANDLE]
rows = []
for name in ('watchdog', 'deadline_archive', 'resource_stop_relay'):
    ready = json.loads((R / name / 'READY.json').read_bytes())
    # Bind creation time; allow a short natural-exit grace. Never terminate another process.
    while True:
        current_creation = process_time(ready['pid'])
        ctypes.set_last_error(0)
        h = k.OpenProcess(0x1000, False, ready['pid'])
        err = ctypes.get_last_error() if not h else None
        code = None
        if h:
            value = wintypes.DWORD()
            assert k.GetExitCodeProcess(h, ctypes.byref(value))
            code = value.value
            k.CloseHandle(h)
        else:
            assert err == 87, 'Control exit cannot be confirmed'
        if current_creation not in (None, ready['creation_time_100ns']) or code != 259:
            break
        assert time.monotonic() < end, 'Control recorded close but process still active'
        time.sleep(.5)
    rows.append({'control': name, 'pid': ready['pid'],
                 'bound_creation_time_100ns': ready['creation_time_100ns'],
                 'observed_creation_time_100ns': current_creation,
                 'exit_code': code, 'open_error': err,
                 'closed_record': json.loads((R / name / 'CLOSED.json').read_bytes())})

O = M / 'ops_final_006'
O.mkdir(exist_ok=False)
for src, dest in [(P / 'FINAL_ARCHIVE_DONE.json', 'FINAL_ARCHIVE_DONE.json'),
                  (R / 'WATCHDOG_CLOSE.json', 'WATCHDOG_CLOSE.json'),
                  (R / 'watchdog/CLOSED.json', 'WATCHDOG_ACTUAL_CLOSED.json'),
                  (R / 'deadline_archive/CLOSED.json', 'DEADLINE_ARCHIVER_CLOSED.json'),
                  (R / 'controller/STOP_EVIDENCE.json', 'STOP_EVIDENCE.json')]:
    (O / dest).write_bytes(src.read_bytes())
save(O / 'NONMODEL_TERMINAL_LIVENESS.json', {'observed_at': now(), 'controls': rows,
    'force_termination_performed': False, 'other_projects_touched': False})
save(M / 'FINAL_OPERATIONAL_RECEIPT.json', {
    'at': now(), 'activation': reg['activation_id'],
    'status': 'C144_CLOSED_NO_AUTOMATIC_CONTINUATION',
    'final_math_commit': last['head'], 'final_math_readback_sha256': sha(rbpath),
    'final_math_readback_file': str(rbpath), 'all_new_payload_bytes_equal': True,
    'old_topology_goal': '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',
    'old_goal_status_last_read': json.loads((R / 'controller/OLD_GOAL_AFTER_METADATA.json').read_bytes()),
    'owned_model_roles_terminal': True, 'native_verifications_inflight': 0,
    'nonmodel_controls': rows, 'provider_internal_cancellation': 'UNKNOWN',
    'T_QN': 'UNRESOLVED', 'T_Q1': 'UNRESOLVED', 'general_CB': 'UNRESOLVED',
    'next_stage_started': False, 'shared_service_changed': False,
    'this_receipt_is_appended_in_successor_commit': True,
    'close_script_sha256': sha(Path(__file__))})
print(json.dumps({'at': now(), 'activation': reg['activation_id'],
                  'status': 'C144_CLOSED', 'final_math_commit': last['head'],
                  'owned_controls_observed_exited': True, 'T_QN': 'UNRESOLVED'}))
