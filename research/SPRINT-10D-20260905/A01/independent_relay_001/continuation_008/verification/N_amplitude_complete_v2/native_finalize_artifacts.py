"""Snapshot this run's audit memory and check stable artifact integrity."""
from pathlib import Path
from fractions import Fraction
import hashlib
import json

base = Path(__file__).resolve().parent
workspace = base.parent.parent
run_id = base.name
memory = workspace / 'memory' / run_id
snapshot = base / 'audit_memory'
snapshot.mkdir(exist_ok=True)
for name in ['meta.json', 'statement_checks.jsonl', 'reference_checks.jsonl',
             'failed_checks.jsonl', 'verification_reports.jsonl', 'events.jsonl']:
    (snapshot / name).write_bytes((memory / name).read_bytes())

payload = json.loads((base / 'verification.json').read_text(encoding='utf-8'))
assert set(payload) == {'verification_report', 'verdict', 'repair_hints'}
assert payload['verdict'] == 'correct'
assert payload['repair_hints'] == ''
assert payload['verification_report']['critical_errors'] == []
assert payload['verification_report']['gaps'] == []
counts = {}
for channel in ['statement_checks', 'reference_checks', 'failed_checks']:
    records = [json.loads(line)['record'] for line in
               (snapshot / (channel + '.jsonl')).read_text(encoding='utf-8').splitlines() if line.strip()]
    counts[channel] = len(records)
    for record in records:
        assert not record.get('critical_errors', [])
        assert not record.get('critical_error')
        assert not record.get('gaps', [])
assert counts == {'statement_checks': 10, 'reference_checks': 2, 'failed_checks': 0}
replay = json.loads((base / 'audit_replay' / 'replay_comparison.json').read_text(encoding='utf-8'))
assert replay['all_replay_checks_passed']
assert replay['fresh_output_matches_every_preserved_json_field']
assert hashlib.sha256((base / 'prompt.md').read_bytes()).hexdigest() == replay['prompt_sha256']
assert Fraction(368889621, 10**9) - Fraction(1, 3) == Fraction(106668863, 3000000000)
required = ['RESULT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd', 'verification.json',
            'replay_certificate.py', 'audit_replay/sphere_exact_v2.py',
            'audit_replay/sphere_exact_v2_raw.json', 'audit_replay/stdout.log',
            'audit_replay/stderr.log', 'audit_replay/replay_comparison.json']
for relative in required:
    assert (base / relative).is_file(), relative
status = {
    'run_id': run_id,
    'native_verification_json_present': True,
    'report_matches_persisted_finding_counts': True,
    'counts': counts,
    'exact_replay_passed': True,
    'submitted_prompt_unchanged': True,
    'required_lane_artifacts_present': True,
    'manifest_excludes': ['CHECKSUMS.sha256', 'log.md (runtime-managed live transcript)']
}
(base / 'artifact_check.json').write_text(json.dumps(status, indent=2) + '\n', encoding='utf-8')
files = sorted(path for path in base.rglob('*') if path.is_file()
               and path.name not in {'CHECKSUMS.sha256', 'log.md'})
entries = [(hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(base).as_posix())
           for path in files]
manifest = base / 'CHECKSUMS.sha256'
manifest.write_text(''.join(digest + '  ' + relative + '\n' for digest, relative in entries), encoding='utf-8')
for line in manifest.read_text(encoding='utf-8').splitlines():
    digest, relative = line.split('  ', 1)
    assert hashlib.sha256((base / relative).read_bytes()).hexdigest() == digest, relative
print(json.dumps({'verified_stable_artifacts': len(entries), 'counts': counts,
                  'manifest_verified': True, 'native_verdict': payload['verdict']}, indent=2))
