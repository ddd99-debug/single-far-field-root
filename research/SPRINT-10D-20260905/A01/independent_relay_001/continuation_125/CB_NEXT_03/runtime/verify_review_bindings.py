"""Read-only byte integrity reproduction for the actual two isolated reports; not a mathematical test."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
B = Path(__file__).resolve().parents[1]
N = B.parents[1] / 'continuation_097/native/generation/results/c018_topology/T030'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda f: json.loads(f.read_bytes())
checks = []
def check(root, row):
    f = (root / row['path']).resolve()
    assert f.is_relative_to(root.resolve())
    raw = f.read_bytes()
    ok = len(raw) == row['bytes'] and sha(raw) == row['sha256']
    checks.append({'path': str(f.relative_to(N)), 'bytes': len(raw), 'sha256': sha(raw), 'match': ok})
    assert ok, str(f)
for row in load(N / 'candidate002/FROZEN_BINDING.json')['files']:
    check(N / 'candidate002', row)
for role in ('R1', 'R2'):
    q = N / 'reviews' / role
    binding = load(q / 'INITIAL_REPORT_BINDING.json')
    for row in binding.get('bound_artifacts', binding.get('files', [])):
        check(q, row)
    digest = load(B / 'ROOT_REVIEW_ADJUDICATION_002.json')['initial_report_sha256'][role]
    assert sha((q / 'INITIAL_REPORT.md').read_bytes()) == digest
out = B / 'execution_evidence/ROOT_REVIEW_BINDING_INTEGRITY.json'
assert not out.exists()
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({'observed_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'Actual byte integrity only, separate from FULL semantic reconstruction and mathematical correctness.',
    'candidate': 'candidate002 conclusions1-4', 'checks': checks,
    'all_compared_bytes_match': True, 'new_model_or_service_requests': 0,
    'metadata_only_source': str(Path(__file__).relative_to(B))}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'all_compared_bytes_match': True, 'checked_file_entries': len(checks), 'mathematical_test': False}))
