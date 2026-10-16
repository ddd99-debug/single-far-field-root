"""Read-only, nonmodel reproduction of the frozen author's exact interval code."""
import hashlib
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / 'native/generation'
lane = G / 'results/cb2d/CB2D-R001-20261016/lanes/X2'
source = lane / 'code/gauge_disk_certificate.cjs'
expected = lane / 'raw/gauge_disk_certificate.json'
node = Path(r'C:\Program Files\nodejs\node.exe')
clock = json.loads((R / 'RUN_CLOCK.json').read_text(encoding='utf-8'))
assert time.time() < clock['HARD_END_unix']
assert source.is_file() and expected.is_file() and node.is_file()
assert not (R / 'GAUGE_REPRODUCTION_RECEIPT.json').exists(), 'Do not overwrite a completed reproduction.'

def now():
    return datetime.now(timezone.utc).isoformat()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write(name, value):
    (R / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

source_bytes = source.read_bytes()
expected_bytes = expected.read_bytes()
command = [str(node), str(source)]
request = {'at_utc_before_execution': now(), 'kind': 'nonmodel_exact_integer_certificate_reproduction',
           'command': command, 'cwd': str(G), 'source_sha256': sha(source_bytes),
           'expected_author_output_sha256': sha(expected_bytes),
           'no_output_path_argument': 'The program prints stdout only; frozen author files remain unchanged.',
           'scope': 'Intermediate plane-wave-gauge positivity counterstep only; no same-data pair, general uniqueness verification, or independent model audit.'}
write('GAUGE_REPRODUCTION_REQUEST.json', request)
request_hash = sha((R / 'GAUGE_REPRODUCTION_REQUEST.json').read_bytes())
write('GAUGE_REPRODUCTION_PREHASH.json', {'at_utc_before_execution': now(), 'request_sha256': request_hash})
run = subprocess.run(command, cwd=G, capture_output=True, timeout=60)
(R / 'GAUGE_REPRODUCTION_STDOUT.json').write_bytes(run.stdout)
(R / 'GAUGE_REPRODUCTION_STDERR.txt').write_bytes(run.stderr)
receipt = {'finished_at_utc': now(), 'exit_code': run.returncode,
           'request_sha256': request_hash, 'stdout_bytes': len(run.stdout),
           'stdout_sha256': sha(run.stdout), 'stderr_bytes': len(run.stderr),
           'stdout_byte_equal_author_output': run.stdout == expected_bytes,
           'source_unchanged': source.read_bytes() == source_bytes,
           'author_output_unchanged': expected.read_bytes() == expected_bytes,
           'node_version': subprocess.check_output([str(node), '--version'], text=True).strip(),
           'mathematical_scope': request['scope'],
           'formalization': 'NOT_STARTED; this is BigInt interval arithmetic plus the separately written analytic tail proof.'}
if run.returncode == 0:
    output = json.loads(run.stdout)
    receipt['certified_interval'] = output['certified_interval']
    receipt['tail_bound'] = output['tail_bound']
write('GAUGE_REPRODUCTION_RECEIPT.json', receipt)
print(json.dumps(receipt, ensure_ascii=False))
assert run.returncode == 0 and run.stdout == expected_bytes
assert receipt['source_unchanged'] and receipt['author_output_unchanged']
