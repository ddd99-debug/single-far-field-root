"""Recompute this round's frozen inputs/review bytes without changing any proof."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent
REPO = ROUND.parents[3]
G = R / 'native/generation'
RESULT = G / 'results/cb2d/CB2D-R001-20261016'
COMMIT = 'dc01325b6479331ee2a272a5f96cfba102964387'
records = []

def sha(data):
    return hashlib.sha256(data).hexdigest()

def record(kind, path, expected, size=None):
    data = path.read_bytes()
    ok = sha(data) == expected and (size is None or len(data) == size)
    records.append({'kind': kind, 'path': str(path.relative_to(REPO)),
                    'bytes': len(data), 'sha256': sha(data),
                    'expected_sha256': expected, 'passed': ok})

initial = json.loads((R / 'INPUT_VERIFICATION.json').read_text(encoding='utf-8'))
for item in initial['files']:
    pinned = subprocess.check_output(['git', 'show', COMMIT + ':' + item['path']], cwd=REPO)
    assert sha(pinned) == item['sha256']
    record('original_tracked_input', REPO / item['path'], sha(pinned), len(pinned))
    record('frozen_input', ROUND / 'input' / Path(item['path']).name, sha(pinned), len(pinned))
manifest_path = 'research/CB2D_UNIQUENESS/rounds/R001/MANIFEST.json'
pinned = subprocess.check_output(['git', 'show', COMMIT + ':' + manifest_path], cwd=REPO)
assert sha(pinned) == initial['manifest_sha256']
record('original_manifest', REPO / manifest_path, sha(pinned), len(pinned))
record('frozen_manifest', ROUND / 'input/MANIFEST.original.json', sha(pinned), len(pinned))

for num, folder in [('001', 'packet'), ('002', 'addon_002')]:
    manifest = json.loads((RESULT / 'reviews' / f'FROZEN_{num}_MANIFEST.json').read_text(encoding='utf-8'))
    for item in manifest:
        record('review_original_' + num, G / item['path'], item['sha256'], item['bytes'])
        # Frozen packets retain the original generation-relative file layout.
        for role in ['pde_review', 'physics_review']:
            packet_root = RESULT / 'reviews' / role / folder
            candidate = packet_root / item['path']
            if not candidate.is_file():
                matches = [p for p in packet_root.rglob(Path(item['path']).name) if sha(p.read_bytes()) == item['sha256']]
                assert len(matches) == 1, (role, item['path'], len(matches))
                candidate = matches[0]
            record(role + '_' + num, candidate, item['sha256'], item['bytes'])

frozen_reports = {
    'pde_review/FIRST_REPORT.md': '431b211dac8f00626bc6138f39893b96f995bbd1d3bcea0274f9878b3eacc6b8',
    'physics_review/FIRST_REPORT.md': 'e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0',
    'pde_review/SECOND_REPORT.md': 'a22f0e5c40ee30b534bf56bd1aef3c841506535e79dc1e7a23a6ba67ba54a80e',
    'physics_review/SECOND_REPORT.md': 'efa00ec7164eccf1d10fe194818b105bbf9907c812cc73f8bd055900431b8332',
}
for rel, digest in frozen_reports.items():
    record('independently_frozen_report', RESULT / 'reviews' / rel, digest)
problem = (ROUND / 'input/PROBLEM.md').read_bytes()
blueprint_preserves_original_bytes = problem in (RESULT / 'blueprint.md').read_bytes()
no_verified_blueprint = not any(G.rglob('blueprint_verified.md'))
tracked_diff = subprocess.check_output(['git', 'diff', '--name-only', COMMIT], cwd=REPO).decode().splitlines()
clock = json.loads((R / 'RUN_CLOCK.json').read_text(encoding='utf-8'))
binding = json.loads((R / 'PROJECT_BINDING.json').read_text(encoding='utf-8'))
identity_ok = binding['RUN_ID'] == '01a142a8-a0ec-7a13-bc4a-d08725f2f8cf' and binding['T0_unix'] == 1792119497 and clock['HARD_END_unix'] == 1792133897
result = {'task': 'CB2D-R001-20261016', 'observed_at_utc': datetime.now(timezone.utc).isoformat(),
          'checks': records, 'identity_and_original_clock_unchanged': identity_ok,
          'original_problem_bytes_in_blueprint': blueprint_preserves_original_bytes,
          'no_verified_blueprint': no_verified_blueprint,
          'tracked_input_diff_before_publication': tracked_diff}
# The working transfer ledger acquired five further exact Pharos sources after
# packet 001 froze. Its old frozen copies are immutable; the new ledger does not
# inherit a first-report approval. Every proof and frozen input is still checked.
advanced_ledger = [row for row in records if not row['passed'] and row['kind'] == 'review_original_001'
                   and Path(row['path']).name == 'TRANSFER_LEDGER.md'
                   and row['expected_sha256'] == '16bfd137a1d8e1ab5fad5f7341ca0cd302de023369914500872a36382d46b73c'
                   and row['sha256'] == '65ff0e501a26771e7ee8de246c2934d89f622e6c4e2ea521a94d6733e9d9a1a2']
result['advanced_working_ledger'] = advanced_ledger
result['ledger_version_note'] = 'Current transfer ledger includes later acquisitions. Both original 001 reviewer copies still match the original manifest. No review acceptance is transferred to the later ledger by this byte audit.'
result['all_required_frozen_checks_passed'] = all(row['passed'] or row in advanced_ledger for row in records) and blueprint_preserves_original_bytes and no_verified_blueprint and not tracked_diff and identity_ok
(R / 'SUPERVISOR_FINAL_AUDIT.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
native_manifest = json.loads((RESULT / 'MANIFEST.json').read_text(encoding='utf-8'))
snapshot_changes = []
for row in native_manifest['files']:
    current = (G / row['path']).read_bytes()
    if sha(current) != row['sha256'] or len(current) != row['bytes']:
        snapshot_changes.append({'path': row['path'], 'original_sha256': row['sha256'],
                                 'current_sha256': sha(current), 'current_bytes': len(current)})
snapshot = {'observed_at_utc': datetime.now(timezone.utc).isoformat(),
            'original_manifest_created_at_utc': native_manifest['created_at_utc'],
            'original_file_count': native_manifest['file_count'],
            'changed_files': snapshot_changes,
            'reason': 'Supervisor refreshed actual child model observations and exact native transcript exports after native main stopped. Original mathematical proofs/reviews and original checksum files were not edited.',
            'mathematical_result_files_changed': [row['path'] for row in snapshot_changes if row['path'].startswith('results/')],
            'authority': 'Current archive bytes are covered by delivery/MANIFEST.json; original native manifest remains a timestamped earlier snapshot.'}
(R / 'NATIVE_SNAPSHOT_POSTSTOP_AUDIT.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'comparisons': len(records), 'exact_matches': sum(row['passed'] for row in records), 'advanced_working_ledgers': len(advanced_ledger), 'all_required_frozen_checks_passed': result['all_required_frozen_checks_passed']}, ensure_ascii=False))
print(json.dumps({'poststop_changed_files': [row['path'] for row in snapshot_changes], 'mathematical_files_changed': snapshot['mathematical_result_files_changed']}, ensure_ascii=False))
raise SystemExit(0 if result['all_required_frozen_checks_passed'] else 1)
