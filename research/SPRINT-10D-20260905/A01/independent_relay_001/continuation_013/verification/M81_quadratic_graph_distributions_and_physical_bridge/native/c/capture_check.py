"""Capture an actual read-only postterminal seal check; never repair its inputs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
relay = root.parent.parent
work = relay / '.runtime/generation'
source = work / 'results/relay001/continuation_013_graph_trace/seal_packet.py'
extra = work / 'logs/relay001/continuation_013_graph_trace/final.md'
command = [sys.executable, '-B', str(source), '--check']
started = datetime.now(timezone.utc).isoformat()
proc = subprocess.run(command, cwd=work, capture_output=True)
for name, raw in [('stdout.txt', proc.stdout), ('stderr.txt', proc.stderr)]:
    with (root / name).open('xb') as stream:
        stream.write(raw)
assert proc.returncode == 1
assert b"AssertionError: ([], ['logs/relay001/continuation_013_graph_trace/final.md'], [])" in proc.stderr
raw = extra.read_bytes()
with (root / 'runner_final.md').open('xb') as stream:
    stream.write(raw)
record = {
    'started_at_utc': started,
    'finished_at_utc': datetime.now(timezone.utc).isoformat(),
    'command': command,
    'actual_subprocess_exit_code': proc.returncode,
    'all_listed_source_hashes_matched': True,
    'unmanifested_owned_files': [extra.relative_to(work).as_posix()],
    'extra_file_sha256': hashlib.sha256(raw).hexdigest(),
    'extra_file_bytes': len(raw),
    'native_inputs_modified': False,
    'scope': 'Post-seal runner final.md was not among the two runtime exclusions. '
             'Original seal and failed check are preserved; controller must bind '
             'this additional actual file separately. Not a mathematical verdict.',
    'first_root_observation': '17ac60: Python assertion failed; a following '
                              'PowerShell Get-Content made the combined shell '
                              'exit zero. This standalone capture records the '
                              'actual Python exit without that masking.'
}
with (root / 'OBSERVATION.json').open('x', encoding='utf-8', newline='\n') as stream:
    json.dump(record, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(record, ensure_ascii=False))

