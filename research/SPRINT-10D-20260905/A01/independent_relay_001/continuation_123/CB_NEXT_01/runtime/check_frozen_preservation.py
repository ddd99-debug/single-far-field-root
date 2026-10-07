"""Final read-only integrity check; outputs only exact digests/counts, no old contents."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess

B = Path(__file__).resolve().parents[1]
REPO = Path('G:/RH_A01_20260908_001/publication')
G = REPO / 'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation'
baseline_path = B / 'PRESERVATION_BASELINE.json'
baseline_raw = baseline_path.read_bytes()
baseline = json.loads(baseline_raw)
out = B / 'execution_evidence/FROZEN_PRESERVATION_RECEIPT.json'
assert not out.exists()
assert (B / 'runtime/native_execution_001/PROCESS_EXIT.json').exists(), 'Check only at actual safe close'

def digest(path):
    hasher = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            hasher.update(block)
    return hasher.hexdigest()

failures = []
for row in baseline['old_native_files']:
    p = G / row['path']
    if not p.is_file() or p.stat().st_size != row['bytes'] or digest(p) != row['sha256']:
        failures.append(row['path'])
for row in baseline['frozen_dependencies']:
    p = REPO / row['repository_path']
    if not p.is_file() or p.stat().st_size != row['bytes'] or digest(p) != row['sha256']:
        failures.append(row['repository_path'])

def git(*args):
    result = subprocess.run(['git', '-c', 'core.fsmonitor=false', *args], cwd=REPO, capture_output=True, check=True)
    return result.stdout.decode('utf-8').strip()

receipt = {'schema': 'cb-next-01-old-integrity-v1', 'observed_utc': datetime.now(timezone.utc).isoformat(),
           'baseline_digest': hashlib.sha256(baseline_raw).hexdigest(),
           'old_native_file_count': len(baseline['old_native_files']),
           'frozen_dependency_count': len(baseline['frozen_dependencies']),
           'changed_or_missing_count': len(failures),
           'all_old_native_and_frozen_dependencies_byte_unchanged': not failures,
           'HEAD_unchanged': git('rev-parse','HEAD') == baseline['head'],
           'branch_unchanged': git('branch','--show-current') == baseline['branch'],
           'original_index_unchanged': digest(Path(baseline['index_path'])) == baseline['index_sha256'],
           'old_private_contents_exported': False, 'hashes_are_not_semantic_novelty_evidence': True}
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8', newline='\n')
print(json.dumps(receipt, indent=2))
assert not failures, 'Preservation failed; details remain local in the actual observed paths'
assert all(receipt[key] for key in ['HEAD_unchanged','branch_unchanged','original_index_unchanged'])
