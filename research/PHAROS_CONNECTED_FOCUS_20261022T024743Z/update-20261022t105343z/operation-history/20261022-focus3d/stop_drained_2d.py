"""Stop only the human-paused 2D project after its native drain receipt."""
from pathlib import Path
import datetime, json, os, signal, socket, subprocess, time

ROOT = Path('/home/ddd/src/Pharos')
PROJECT = 'sff2d-connected'
P = ROOT / 'runtime/projects' / PROJECT
CONTROL = Path('/mnt/g/AI4Math/Pharos-local/research-steering/20261022-focus3d')
SESSION = 'pharos-v3-sff2d'

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def dump(n, value):
    (CONTROL / n).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def cli(*args):
    q = subprocess.run(['bash', '/mnt/g/AI4Math/Pharos-local/control.sh', *args],
                       capture_output=True, text=True, timeout=30)
    return {'args': list(args), 'returncode': q.returncode,
            'stdout': q.stdout if args and args[0] == 'watch' else q.stdout[-4500:], 'stderr': q.stderr[-1500:]}

def process(pid):
    d = Path('/proc') / str(pid)
    try:
        args = (d / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace').strip()
        cwd = str((d / 'cwd').resolve(strict=True))
        fields = (d / 'stat').read_text().rsplit(')', 1)[1].split()
        ownership = {}
        # Inspect only project/home identity variables, never credential values.
        try:
            for item in (d / 'environ').read_bytes().split(b'\0'):
                for key in [b'CODEX_HOME', b'PHAROS_PROJECT', b'PHAROS_PROJECT_DIR', b'PHAROS_PROJECT_ROOT']:
                    if item.startswith(key+b'='):
                        ownership[key.decode()] = item[len(key)+1:].decode(errors='replace')
        except (FileNotFoundError, PermissionError, ProcessLookupError):
            pass
        return {'pid': int(pid), 'ppid': int(fields[1]), 'start_ticks': fields[19],
                'cwd': cwd, 'command': args, 'ownership_env': ownership}
    except (FileNotFoundError, PermissionError, ProcessLookupError):
        return None

def inventory():
    allp = {}
    for d in Path('/proc').iterdir():
        if d.name.isdigit():
            q = process(int(d.name))
            if q:
                allp[q['pid']] = q
    selected = {}
    for pid, q in allp.items():
        cwd_inside = q['cwd'] == str(P) or q['cwd'].startswith(str(P) + '/')
        model_or_wrapper = any(s in q['command'] for s in ['codex', 'pharos', 'mcp', 'uvicorn'])
        explicit_service = PROJECT in q['command'] and str(ROOT) in q['command']
        environment_owned = any(v == PROJECT or v == str(P) or v.startswith(str(P)+'/') for v in q['ownership_env'].values())
        if (cwd_inside and model_or_wrapper) or explicit_service or environment_owned:
            selected[pid] = q
    changed = True
    while changed:
        changed = False
        for pid, q in allp.items():
            if q['ppid'] in selected and pid not in selected:
                selected[pid] = q; changed = True
    return selected

def remaining_owned(pinned):
    result = inventory()
    for pid, old in pinned.items():
        current = process(pid)
        if current and current['start_ticks'] == old['start_ticks']:
            result[pid] = current
    return result

ready_path = P / 'control/focus-20261022/DRAIN_READY.json'
ready = json.loads(ready_path.read_text())
assert ready.get('ready_for_ops_stop') is True
assert ready.get('native_goal_status') == 'paused'
assert not ready.get('in_flight_audit_remaining')
assert not ready.get('active_research_roles')
watch = cli('watch', '--once', '--json')
assert watch['returncode'] == 0
snapshot = json.loads(watch['stdout'])
two = next(p for p in snapshot['projects'] if p['name'] == PROJECT)
assert two['timing']['current_status'] == 'paused'
assert not two['verifier'].get('busy')
assert not any(w.get('alive') for w in two.get('workers', []))
assert not any(w.get('alive') for w in two.get('helpers', []))
before = inventory()
dump('2D_BEFORE_STOP.json', {'at': now(), 'drain_receipt': ready, 'processes': list(before.values())})

# The shared keep-mains script only resumes existing sessions. It does not
# recreate this session after removal; leave it running for the 3D project.
panes = subprocess.run(['tmux', 'list-panes', '-t', '=' + SESSION, '-F',
                        '#{pane_id}\t#{pane_current_path}'], capture_output=True, text=True)
if panes.returncode == 0:
    lines = panes.stdout.splitlines()
    assert len(lines) == 1 and Path(lines[0].split('\t', 1)[1]).resolve() == P.resolve()
    subprocess.run(['tmux', 'kill-session', '-t', '=' + SESSION], check=True)

results = [cli('stop', PROJECT), cli('verify', 'down', PROJECT),
           cli('index', 'down', PROJECT), cli('monitor', 'down', PROJECT)]
dump('2D_STOP_COMMANDS.json', {'at': now(), 'commands': results})
time.sleep(1)
remaining = remaining_owned(before)
signals = []
for pid, old in remaining.items():
    current = process(pid)
    if current and current['start_ticks'] == old['start_ticks']:
        # Inventory membership has been re-established immediately before the
        # signal. Signal individual project processes, never a shared group.
        assert pid in remaining_owned(before)
        os.kill(pid, signal.SIGTERM)
        signals.append({'pid': pid, 'signal': 'TERM', 'start_ticks': current['start_ticks']})
time.sleep(2)
remaining = remaining_owned(before)
for pid, old in remaining.items():
    current = process(pid)
    if current and current['start_ticks'] == old['start_ticks']:
        assert pid in remaining_owned(before)
        os.kill(pid, signal.SIGKILL)
        signals.append({'pid': pid, 'signal': 'KILL', 'start_ticks': current['start_ticks']})
time.sleep(1)
remaining = remaining_owned(before)
post = cli('watch', '--once', '--json')
assert post['returncode'] == 0
post_snapshot = json.loads(post['stdout'])
dump('WATCH_AFTER_2D_STOP.json', post_snapshot)
two = next(p for p in post_snapshot['projects'] if p['name'] == PROJECT)
cfg = json.loads((P / 'project.json').read_text())
ports = {two['verifier'].get('port'), cfg.get('verify_port'), cfg.get('index_port')}
listening = []
for port in sorted(p for p in ports if isinstance(p, int)):
    with socket.socket() as probe:
        probe.settimeout(0.4)
        if probe.connect_ex(('127.0.0.1', port)) == 0:
            listening.append(port)
receipt = {'at': now(), 'project': PROJECT, 'native_goal_status': two['timing']['current_status'],
           'main_alive': two['main']['alive'], 'active_workers': [w['name'] for w in two['workers'] if w.get('alive')],
           'active_helpers': [w['name'] for w in two['helpers'] if w.get('alive')],
           'verifier': two['verifier'], 'remaining_project_processes': list(remaining.values()),
           'signals': signals, 'registered_ports_still_listening': listening,
           'local_stop_confirmed': not remaining and not two['main']['alive'] and not listening,
           'local_research_files_preserved': True, 'other_project_stop_actions': False,
           'provider_cancellation': 'not claimed; in-flight audits drained before local stop'}
dump('2D_STOPPED.json', receipt)
assert receipt['local_stop_confirmed'] and receipt['native_goal_status'] == 'paused'
print(json.dumps(receipt, ensure_ascii=False, indent=2))
