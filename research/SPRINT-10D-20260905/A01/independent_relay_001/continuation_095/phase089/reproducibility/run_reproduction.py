from pathlib import Path
import subprocess, sys, json, hashlib, datetime, difflib
root = Path(__file__).resolve().parent
utc = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
records = []
for name in ['seed_interval.py', 'radial_replay.py']:
    p = root / 'reproduction_001' / name
    start = utc()
    r = subprocess.run([sys.executable, str(p)], cwd=p.parent, capture_output=True)
    end = utc()
    (p.parent / (name + '.stdout.txt')).write_bytes(r.stdout)
    (p.parent / (name + '.stderr.txt')).write_bytes(r.stderr)
    records.append({'script': name, 'script_sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'command_portable': ['python', name], 'python_version': sys.version, 'start_utc': start, 'end_utc': end, 'exit_code': r.returncode, 'stdout_sha256': hashlib.sha256(r.stdout).hexdigest(), 'stderr_sha256': hashlib.sha256(r.stderr).hexdigest()})
(root / 'REPLAY_RECEIPT.json').write_text(json.dumps(records, indent=2)+chr(10), encoding='utf-8')
a=(root/'original_certificates'/'seed_interval_original.py').read_text(encoding='utf-8').splitlines(True)
b=(root/'reproduction_001'/'seed_interval.py').read_text(encoding='utf-8').splitlines(True)
(root/'PORTABLE_HARNESS.diff').write_text(''.join(difflib.unified_diff(a,b,fromfile='seed_interval_original.py',tofile='seed_interval.py')),encoding='utf-8')
print(json.dumps(records, indent=2))
if any(x['exit_code'] for x in records): sys.exit(1)
