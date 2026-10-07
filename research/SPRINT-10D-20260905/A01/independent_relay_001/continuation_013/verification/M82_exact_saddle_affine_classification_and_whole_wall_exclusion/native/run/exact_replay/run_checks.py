"""Capture the actual bounded standard-library check, never overwrite."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess, sys
root=Path(__file__).resolve().parent
names=['CHECKS.json','CHECKS.stdout.json','CHECKS.stderr.txt','RUN_RECORD.json']
assert all(not (root/n).exists() for n in names)
start=datetime.now(timezone.utc).isoformat()
command=[sys.executable,'-B',str(root/'check_saddle.py')]
proc=subprocess.run(command,cwd=root,capture_output=True)
for n,b in [('CHECKS.stdout.json',proc.stdout),('CHECKS.stderr.txt',proc.stderr)]:
    with (root/n).open('xb') as f:f.write(b)
record={'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
    'command':command,'actual_exit_code':proc.returncode,'native_or_helper_invoked':False,
    'stdout_sha256':hashlib.sha256(proc.stdout).hexdigest(),'stdout_bytes':len(proc.stdout),
    'stderr_sha256':hashlib.sha256(proc.stderr).hexdigest(),'stderr_bytes':len(proc.stderr),
    'script_sha256':hashlib.sha256((root/'check_saddle.py').read_bytes()).hexdigest()}
with (root/'RUN_RECORD.json').open('x',encoding='utf-8',newline='\n') as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps(record))
if proc.returncode:raise SystemExit(proc.returncode)
assert proc.stdout==(root/'CHECKS.json').read_bytes()
assert json.loads(proc.stdout)['all_checks_passed']
