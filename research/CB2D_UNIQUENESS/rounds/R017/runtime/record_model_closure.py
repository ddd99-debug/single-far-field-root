"""Read-only lifecycle/PID evidence after the existing watchdog has closed R017."""
from pathlib import Path
import datetime, hashlib, json, subprocess

R = Path(__file__).resolve().parent
ROOT = R.parent
assert (R / 'WATCHDOG_FINISHED.json').is_file()
assert json.loads((R / 'DISPATCH_GATE.json').read_text())['status'] == 'CLOSED'
assert json.loads((R / 'DEADLINE_GOAL_PAUSE_READBACK.json').read_text())['identity_preserved']
rows = []
for folder in sorted((R / 'dispatches').iterdir()):
    if not (folder / 'DISPATCH.json').is_file():
        continue
    d = json.loads((folder / 'DISPATCH.json').read_text())
    comp = json.loads((folder / 'COMPLETION.json').read_text()) if (folder / 'COMPLETION.json').is_file() else None
    life = []
    for line in (folder / 'events.jsonl').read_bytes().splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get('type') in {'thread.started', 'turn.started', 'turn.completed', 'turn.failed', 'error'}:
            life.append(e)
    proc = json.loads((folder / 'PROCESS.json').read_text())
    own = json.loads((R / 'owned' / (folder.name + '.json')).read_text())
    ids = [own['pid'], proc['pid']]
    # Read only these exact own PIDs, plus R017-scoped paths to detect a remaining
    # orphan helper. No process is stopped by this archival script.
    ps = "$targets=@(" + ','.join(str(p) for p in ids) + "); @(Get-CimInstance Win32_Process | Where-Object { $targets -contains $_.ProcessId } | ForEach-Object { [pscustomobject]@{pid=$_.ProcessId;created=$_.CreationDate.ToUniversalTime().ToString('o');command=$_.CommandLine} }) | ConvertTo-Json -Compress"
    check = subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, check=True)
    observation = json.loads(check.stdout.decode('utf-8-sig')) if check.stdout.strip() else []
    if isinstance(observation, dict):
        observation = [observation]
    rows.append({'stage': folder.name, 'role': d['role'], 'resume_thread': d['resume_thread'],
                 'completion': comp, 'lifecycle': life, 'observed_pids': observation,
                 'all_target_pids_absent': not observation,
                 'natural_turn_completed': any(e['type'] == 'turn.completed' for e in life)
                     and comp is not None and comp['exit_code'] == 0 and comp['final_exists'],
                 'prompt_sha256': d['prompt_sha256']})
escaped_root = str(ROOT).replace("'", "''")
clients=[]
for name in ['control_probe_read','activation_goal_rpc','production_goal_rpc']:
    record=R/name/'PROCESS.json'
    if record.is_file():
        metadata=json.loads(record.read_text())
        stop=R/name/'STOP.json'
        clients.append({'client':name,'process':metadata,'stop':json.loads(stop.read_text()) if stop.exists() else None})
controller_pids=[json.loads((R/'WATCHDOG_LAUNCH.json').read_text())['pid'],json.loads((R/'WATCHDOG_ARMED.json').read_text())['pid']]+[x['process']['pid'] for x in clients]
ps="$targets=@("+','.join(str(x) for x in controller_pids)+"); @(Get-CimInstance Win32_Process | Where-Object { $targets -contains $_.ProcessId } | Select-Object ProcessId,ParentProcessId,CommandLine) | ConvertTo-Json -Compress"
check=subprocess.run(['powershell','-NoProfile','-Command',ps],capture_output=True,check=True)
controller_observation=json.loads(check.stdout.decode('utf-8-sig')) if check.stdout.strip() else []
ps = "$scope='" + escaped_root + "'; @(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine.IndexOf($scope,[StringComparison]::OrdinalIgnoreCase) -ge 0 } | Select-Object ProcessId,ParentProcessId,CommandLine) | ConvertTo-Json -Compress"
check = subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, check=True)
scoped = json.loads(check.stdout.decode('utf-8-sig')) if check.stdout.strip() else []
payload = {'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'activation_id': json.loads((R / 'RUN_CLOCK.json').read_text())['activation_id'],
           'stages': rows, 'all_native_stages_naturally_completed': all(x['natural_turn_completed'] for x in rows),
           'all_exact_model_and_runner_pids_absent': all(x['all_target_pids_absent'] for x in rows),
           'remaining_R017_path_processes': scoped,
           'owned_control_clients':clients,'controller_pid_observation':controller_observation,
           'all_exact_controller_pids_absent':not controller_observation,
           'read_only': True, 'other_project_targets': [],
           'scope_note': 'Path observations may include this archival script or its query shell. No absent/PID-reused process is claimed forcibly cancelled. Native turn.completed is the evidence for naturally completed model work.'}
dest = R / 'MODEL_LIFECYCLE_CLOSURE.json'
with dest.open('x', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)
    f.write('\n')
print(json.dumps({k: payload[k] for k in ['at_utc', 'all_native_stages_naturally_completed', 'all_exact_model_and_runner_pids_absent']}))
assert payload['all_native_stages_naturally_completed'], 'Do not label interrupted/failed stages naturally completed'
