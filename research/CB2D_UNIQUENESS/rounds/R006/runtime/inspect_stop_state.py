"""Read-only checks after the native R006 runner stops; never kill a process."""
import hashlib
import json
import os
import socket
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
attempt = json.loads((R/'CURRENT_EXECUTION_ATTEMPT.json').read_text(encoding='utf-8'))
ACTIVE = R/attempt['relative_path']
stop_path = ACTIVE / 'NATIVE_PROCESS_STOP.json'
assert stop_path.is_file(), 'Native R006 runner has not recorded termination.'
stop = json.loads(stop_path.read_text(encoding='utf-8'))
main = json.loads((ACTIVE / 'NATIVE_MAIN_PROCESS.json').read_text(encoding='utf-8'))
verifier = json.loads((ACTIVE / 'VERIFIER_PROCESS.json').read_text(encoding='utf-8'))
marker = str(R).replace("'", "''")
command = (
    "$roundMarker='" + marker + "'; "
    "Get-CimInstance Win32_Process | Where-Object { "
    "($_.ProcessId -eq " + str(main['pid']) + " -or $_.ProcessId -eq " + str(verifier['pid']) + ") -or "
    "(($_.Name -match '^(python|pythonw|codex|node)(\\.exe)?$') -and "
    "$_.CommandLine -like ('*'+$roundMarker+'*') -and $_.ProcessId -ne " + str(os.getpid()) +
    " -and $_.ProcessId -ne " + str(os.getppid()) + ") "
    "} | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | ConvertTo-Json -Compress"
)
observed = subprocess.run(['powershell', '-NoProfile', '-Command', command], capture_output=True, timeout=30)
assert observed.returncode == 0, observed.stderr.decode(errors='replace')
raw = observed.stdout.decode('utf-8-sig', errors='replace').strip()
processes = json.loads(raw) if raw else []
if isinstance(processes, dict):
    processes = [processes]
processes = [dict({key: item.get(key) for key in ['ProcessId', 'ParentProcessId', 'Name', 'CreationDate']},
                  command_sha256=hashlib.sha256((item.get('CommandLine') or '').encode()).hexdigest(),
                  matches_R006_path=str(R).lower() in (item.get('CommandLine') or '').lower())
             for item in processes]

def open_port(port):
    with socket.socket() as probe:
        probe.settimeout(2)
        return probe.connect_ex(('127.0.0.1', port)) == 0

life = json.loads((R / 'ROLE_LIFECYCLE_OBSERVED.json').read_text(encoding='utf-8'))
output = {
    'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'round': 'CB2D-R006-20261016', 'RUN_ID': main['RUN_ID'],
    'native_runner_stop_record': stop,
    'native_runner_stop_sha256': hashlib.sha256(stop_path.read_bytes()).hexdigest(),
    'owned_main_pid': main['pid'], 'owned_verifier_pid': verifier['pid'],
    'excluded_this_probe_and_launcher_pids': [os.getpid(), os.getppid()],
    'remaining_bound_pid_or_R006_native_processes': processes,
    'owned_port_8193_open': open_port(8193),
    'role_lifecycle_evidence': 'ROLE_LIFECYCLE_OBSERVED.json',
    'role_lifecycle_sha256': hashlib.sha256((R / 'ROLE_LIFECYCLE_OBSERVED.json').read_bytes()).hexdigest(),
    'actions_by_this_check': [],
    'other_project_process_or_service_actions': [],
    'provider_level_stop': 'No separate provider cancellation receipt is available; native lifecycle/CLI exits and owned local processes are reported exactly.',
    'goal_pause_evidence': 'GOAL_PAUSE_RESPONSE.json is the separate interface record; process exit alone does not attest Goal pause.'
}
output['owned_local_stop_checks_pass'] = not processes and not output['owned_port_8193_open']
(R / 'STOP_EVIDENCE.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(output, ensure_ascii=False))
