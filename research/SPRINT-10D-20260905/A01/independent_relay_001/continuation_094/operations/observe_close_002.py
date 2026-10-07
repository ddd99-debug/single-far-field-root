"""Read-only retry with empty process lists serialized as explicit arrays."""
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
command = "$c094Processes = Get-CimInstance Win32_Process; $c094Observation = @{ remaining_owned_processes = @($c094Processes | Where-Object { $_.ProcessId -in @(" + ','.join(map(str, known)) + ") } | Select-Object ProcessId,ParentProcessId,Name,CreationDate); original_uuid_matched_processes = @($c094Processes | Where-Object { $_.Name -in @('node.exe','codex.exe') -and $_.CommandLine -match '" + uuid + "' } | Select-Object ProcessId,ParentProcessId,Name,CreationDate) }; $c094Observation | ConvertTo-Json -Depth 4 -Compress"
result = subprocess.run(['powershell', '-NoProfile', '-Command', command], capture_output=True, text=True, check=True)
observation = json.loads(result.stdout)
receipt = {'observed_utc': datetime.now(timezone.utc).isoformat(),
           'same_native_uuid': uuid, 'native_terminal_exit_code': terminal['exit_code'],
           'native_finished_utc': terminal['finished_utc'], 'tracked_native_pids': known,
           **observation,
           'scope': 'Read-only observation of known wrapper/node PIDs and original-UUID node/codex command lines; not all-machine idleness.',
           'no_process_killed': True, 'no_service_restarted': True,
           'tool_error_preserved': 'observe_close.py asserted two JSON lines; Windows PowerShell omits output for empty piped arrays. This retry uses one object containing explicit arrays; no process operation occurred.'}
with (A / 'runtime/ROOT_CLOSE_PROCESS_OBSERVATION.json').open('x', encoding='utf-8') as handle:
    json.dump(receipt, handle, ensure_ascii=False, indent=2)
print(json.dumps(receipt, ensure_ascii=False, indent=2))
