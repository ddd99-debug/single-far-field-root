"""Administrative native Goal pause; no model turn and no database writes here."""
import datetime
import argparse
import json
import os
from pathlib import Path
import selectors
import subprocess

root = Path('/home/ddd/src/Pharos/runtime/projects/sff2d-connected')
out = root / 'control/focus-20261022'
parser = argparse.ArgumentParser()
parser.add_argument('--receipt-name', default='NATIVE_GOAL_PAUSE_RECEIPT.json')
args = parser.parse_args()
assert '/' not in args.receipt_name and args.receipt_name.endswith('.json')
thread_id = '01a15df5-877c-7f63-bc37-e4d60699fa36'
assert Path(os.environ['CODEX_HOME']).resolve() == (root / '.codex-home').resolve()
receipt = {'reason': 'Explicit human RESOURCE_FOCUS_20261022 pause instruction',
           'thread_id': thread_id, 'transport': 'native codex app-server stdio JSON-RPC',
           'started_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'calls': []}
err = (out / 'pause_native_goal.stderr.log').open('w')
proc = subprocess.Popen(['codex', 'app-server', '--stdio'], cwd=root,
                        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err,
                        text=True, bufsize=1)
selector = selectors.DefaultSelector()
selector.register(proc.stdout, selectors.EVENT_READ)

def call(call_id, method, params):
    request = {'id': call_id, 'method': method, 'params': params}
    proc.stdin.write(json.dumps(request) + '\n')
    proc.stdin.flush()
    while True:
        if not selector.select(timeout=15):
            raise TimeoutError(method)
        line = proc.stdout.readline()
        if not line:
            raise RuntimeError('native app-server exited')
        reply = json.loads(line)
        if reply.get('id') == call_id:
            receipt['calls'].append({'request': request, 'response': reply})
            if 'error' in reply:
                raise RuntimeError(json.dumps(reply['error']))
            return reply['result']

try:
    call(1, 'initialize', {'clientInfo': {'name': 'pharos_native_pause', 'version': '1.0'},
                           'capabilities': {'experimentalApi': True}})
    proc.stdin.write(json.dumps({'method': 'initialized'}) + '\n')
    proc.stdin.flush()
    before = call(2, 'thread/goal/get', {'threadId': thread_id})
    changed = call(3, 'thread/goal/set', {'threadId': thread_id, 'status': 'paused'})
    after = call(4, 'thread/goal/get', {'threadId': thread_id})
    receipt['before'] = before
    receipt['after'] = after
    receipt['ok'] = True
except Exception as exc:
    receipt['ok'] = False
    receipt['error'] = str(exc)
finally:
    receipt['finished_at_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    (out / args.receipt_name).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()
    err.close()
print(json.dumps(receipt, ensure_ascii=False, indent=2))
raise SystemExit(0 if receipt['ok'] else 1)
