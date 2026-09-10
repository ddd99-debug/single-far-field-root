"""Recover only explicitly supplied companion files; do not segment proof items."""
from pathlib import Path
import hashlib, json, subprocess, sys

run = Path(__file__).resolve().parent
prompt = run / 'prompt.md'
raw = prompt.read_bytes()
lines = raw.splitlines(keepends=True)
out = run / 'submitted_companions'
out.mkdir(exist_ok=False)
specs = [
 ('FULL_REPRODUCTION_BYTES_V3.json',1668,1802),
 ('decode_reproduction_v3.py',1809,1842),
 ('actual_block_02_certificate.json',4621,7516),
 ('actual_algebra_checks.json',7523,7576),
 ('ANGULAR_EXACT_OBSERVATION.json',7583,7615),
 ('signed_block_02_certificate.json',9005,11900),
 ('radial_head_check.json',11907,13862),
 ('transform_checks.json',13869,14111),
 ('reduction_checks.json',14118,14180),
 ('exact_output.json',14187,14256),
 ('decay_output.json',14263,14284),
]
receipt={'prompt_bytes':len(raw),'prompt_sha256':hashlib.sha256(raw).hexdigest(),'files':[]}
for name,first,last in specs:
    data=b''.join(lines[first-1:last])
    with (out/name).open('xb') as f: f.write(data)
    if name.endswith('.json'): json.loads(data)
    receipt['files'].append({'name':name,'first_line':first,'last_line':last,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
with (run/'packet_extraction_receipt.json').open('x',encoding='utf-8',newline='\n') as f: json.dump(receipt,f,indent=2)
cmd=[sys.executable,'-X','utf8','-B',str(out/'decode_reproduction_v3.py'),'--bundle',str(out/'FULL_REPRODUCTION_BYTES_V3.json'),'--new-root',str(run/'reproduction')]
p=subprocess.run(cmd,capture_output=True)
for name,data in [('decode.stdout.json',p.stdout),('decode.stderr.txt',p.stderr)]:
    with (run/name).open('xb') as f:f.write(data)
print(json.dumps({'exit_code':p.returncode,'command':cmd,'stdout_bytes':len(p.stdout),'stderr_bytes':len(p.stderr),'extraction':receipt},indent=2))
if p.returncode: print(p.stderr.decode('utf-8',errors='replace'))
sys.exit(p.returncode)
