"""Reproduce restored, unchanged finite diagnostics in a fresh isolated tree."""
from pathlib import Path
import datetime, hashlib, json, shutil, subprocess, sys

base = Path(__file__).resolve().parent
src = base / 'restored/generation/results/relay001/continuation_016_mellin_borel'
generation = base / 'audit_root/execute/generation'
out = generation / 'results/relay001/continuation_016_mellin_borel'
logs = generation / 'logs/relay001/continuation_016_mellin_borel'
out.mkdir(parents=True, exist_ok=True)
logs.mkdir(parents=True, exist_ok=True)
records = []
for name in ('certify_blocks.py', 'local_mellin_exact.py', 'endpoint_exact_checks.py'):
    target = out / name
    assert not target.exists()
    shutil.copyfile(src / name, target)
    assert target.read_bytes() == (src / name).read_bytes()
    records.append({'source': str(src / name), 'execution_copy': str(target),
                    'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})

runs = []
for name in ('local_mellin_exact.py', 'endpoint_exact_checks.py'):
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    command = [sys.executable, '-Xutf8', '-B', str(out / name)]
    result = subprocess.run(command, cwd=generation, capture_output=True)
    (logs / (name + '.stdout.txt')).write_bytes(result.stdout)
    (logs / (name + '.stderr.txt')).write_bytes(result.stderr)
    runs.append({'command': command, 'cwd': str(generation), 'start_utc': start,
                 'end_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                 'exit_code': result.returncode})
    assert result.returncode == 0

native_mellin = base / 'restored/generation/results/relay001/continuation_016_mellin_borel/local_mellin_exact_output.json'
fresh_mellin = out / 'local_mellin_exact_output.json'
assert native_mellin.read_bytes() == fresh_mellin.read_bytes()
native_endpoint = base / 'restored/generation/logs/relay001/continuation_016_mellin_borel/endpoint_exact_checks.json'
fresh_endpoint = logs / 'endpoint_exact_checks.json'
old = json.loads(native_endpoint.read_bytes())
new = json.loads(fresh_endpoint.read_bytes())
differences = [k for k in old.keys() | new.keys() if old.get(k) != new.get(k)]
assert differences == ['timestamp_utc']
report = {'source_bindings': records, 'runs': runs,
          'mellin_raw_byte_identity': True,
          'mellin_sha256': hashlib.sha256(fresh_mellin.read_bytes()).hexdigest(),
          'mellin_check_counts': json.loads(fresh_mellin.read_bytes())['checks'],
          'endpoint_changed_fields': differences,
          'endpoint_all_mathematical_values_identical': True,
          'scope': 'Finite exact diagnostics only; infinite proofs checked analytically.'}
(base / 'audit_root/REPRODUCTION.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report, indent=2))
