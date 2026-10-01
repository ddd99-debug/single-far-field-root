from pathlib import Path
from datetime import datetime, timezone
import json, subprocess

A = Path(__file__).resolve().parents[1]
E = A / 'runtime/native_execution_001'
started = json.loads((E / 'STARTED.json').read_bytes())
terminal = json.loads((E / 'TERMINAL.json').read_bytes())
assert terminal['exit_code'] == 0 and terminal['session_uuid'] == started['session_uuid']
known = [started['wrapper_pid'], started['native_node_pid']]
uuid = started['session_uuid']
command = "$c094Processes = Get-CimInstance Win32_Process; @($c094Processes | Where-Object { $_.ProcessId -in @(" + ','.join(map(str, known)) + ") } | Select-Object ProcessId,ParentProcessId,Name,CreationDate) | ConvertTo-Json -Depth 3 -Compress; @($c094Processes | Where-Object { $_.Name -in @('node.exe','codex.exe') -and $_.CommandLine -match '" + uuid + "' } | Select-Object ProcessId,ParentProcessId,Name,CreationDate) | ConvertTo-Json -Depth 3 -Compress"
result = subprocess.run(['powershell', '-NoProfile', '-Command', command], capture_output=True, text=True, check=True)
rows = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
assert len(rows) == 2
remaining, matched = rows
receipt = {'observed_utc': datetime.now(timezone.utc).isoformat(),
           'same_native_uuid': uuid, 'native_terminal_exit_code': terminal['exit_code'],
           'native_finished_utc': terminal['finished_utc'], 'tracked_native_pids': known,
           'remaining_owned_processes': remaining, 'original_uuid_matched_processes': matched,
           'scope': 'Read-only observation of known wrapper/node PIDs and original-UUID node/codex command lines; not all-machine idleness.',
           'no_process_killed': True, 'no_service_restarted': True}
with (A / 'runtime/ROOT_CLOSE_PROCESS_OBSERVATION.json').open('x', encoding='utf-8') as handle:
    json.dump(receipt, handle, ensure_ascii=False, indent=2)
print(json.dumps(receipt, ensure_ascii=False, indent=2))
