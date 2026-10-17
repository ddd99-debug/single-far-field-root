"""Check stopped R005 packet bytes and evidence boundaries, not mathematical validity."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / 'native/generation'
P = G / 'results/cb2d/CB2D-R001-20261016'
CANDIDATE_SHA = 'b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb'
ORIGINAL_SHA = '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def check_entry(root, row):
    source = root / row['path'].replace('\\', '/')
    assert source.resolve().is_relative_to(root.resolve())
    data = source.read_bytes()
    return {'path': row['path'], 'bytes_match': len(data) == row['bytes'],
            'hash_matches': sha(data) == row['sha256'].lower()}

active = R / read(R / 'CURRENT_EXECUTION_ATTEMPT.json')['relative_path']
assert (active / 'NATIVE_PROCESS_STOP.json').is_file(), 'Research is still active.'
required = ['RESULT.md', 'RESUME.md', 'DEPENDENCIES.md', 'MANIFEST.json',
            'reviews/corner_scope/ROOT_ADJUDICATION.md']
assert all((P / name).is_file() for name in required)
manifest = read(P / 'MANIFEST.json')
assert manifest['path_basis'] == 'current workspace relative'
rows = manifest['entries']
native_checks = [check_entry(G, row) for row in rows]

scope = P / 'reviews/corner_scope'
frozen_manifest = read(scope / 'frozen/FROZEN_MANIFEST.json')
frozen_checks = [check_entry(G, row) for row in frozen_manifest['entries']]
assert len(frozen_checks) == 19
candidate = scope / 'frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md'
candidate_matches = sha(candidate.read_bytes()) == CANDIDATE_SHA
original = (G / 'data/cb2d/CB2D-R001-20261016.md').read_bytes()
original_matches = sha(original) == ORIGINAL_SHA and original == (scope / 'frozen/ORIGINAL_PROBLEM.md').read_bytes()

reports = []
expected_reports = {'R1': 'f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a',
                    'R2': '6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246'}
for role, expected in expected_reports.items():
    freeze = read(scope / role / 'runtime/FIRST_REPORT_FREEZE.json')
    data = (scope / role / 'FIRST_REPORT.md').read_bytes()
    reports.append({'role': role, 'sha256': sha(data), 'bytes': len(data),
        'hash_matches': sha(data) == freeze['sha256'].lower() == expected,
        'bytes_match': len(data) == freeze['bytes'],
        'candidate_matches': freeze['candidate_sha256'] == CANDIDATE_SHA,
        'frozen_at_utc': freeze.get('frozen_utc', freeze.get('freeze_utc')),
        'evidence_level': 'NONAUTHOR_MODEL_AUDIT_ONLY'})

compiled = P / 'PROOF.md'
compiled_check = None
if compiled.is_file():
    body = compiled.read_bytes()
    compiled_check = {'sha256': sha(body),
        'proof_equals_exact_frozen_C': body == candidate.read_bytes(),
        'original_problem_preserved_separately': (P / 'ORIGINAL_PROBLEM.md').read_bytes() == original,
        'scope': 'PROOF.md is the exact scoped C proof; ORIGINAL_PROBLEM.md separately preserves the unchanged full target. This is not a complete original-target blueprint.'}

log_paths = [R / 'VERIFIER_SERVER.log'] + list((R / 'attempts').glob('*/VERIFIER_SERVER.log'))
logs = [{'path': path.relative_to(R).as_posix(),
         'post_verify_count': sum('POST /verify' in line for line in path.read_text(encoding='utf-8', errors='replace').splitlines())}
        for path in log_paths if path.is_file()]
audit = read(R / 'DISPATCH_AUDIT.json')
flags = {
    'exact_C_candidate_matches': candidate_matches,
    'same_original_problem_bytes_match': original_matches,
    'exported_proof_and_original_exact': bool(compiled_check) and compiled_check['proof_equals_exact_frozen_C'] and compiled_check['original_problem_preserved_separately'],
    'all_saved_dispatch_hashes_match': all(row['saved_file_hash_matches'] for row in audit['ledger_records']),
    'all_auxiliary_return_files_present': all(row['receipt_file_exists'] for row in audit.get('auxiliary_receipt_records', [])),
    'all_actual_dispatches_associated': not audit['unassociated_dispatch_calls'] and
        not any(row.get('temporal_match') is False for row in audit['dispatch_time_associations']),
    'verified_blueprint_absent': not (P / 'blueprint_verified.md').exists(),
    'no_whole_problem_verifier_POST': bool(logs) and all(row['post_verify_count'] == 0 for row in logs),
}
checks_pass = all(flags.values()) and bool(native_checks) and all(
    row['hash_matches'] and row['bytes_match'] for row in native_checks + frozen_checks + reports)
checks_pass = checks_pass and all(row['candidate_matches'] for row in reports)
output = {
    'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'verification_kind': 'Assembly, exact bytes and actual interface evidence only; not a proof certificate.',
    'manifest_schema_note': 'The first checker expected a results-relative files field and stopped with KeyError before any hash check. Inspection established the actual entries/current-workspace-relative schema; every exact manifest entry is now checked from G without changing the manifest.',
    'flags': flags, 'native_manifest_checks': native_checks,
    'frozen_review_inputs': frozen_checks, 'first_report_freeze_checks': reports,
    'optional_compendium_check': compiled_check, 'owned_verifier_logs': logs,
    'all_assembly_checks_pass': checks_pass,
    'scope': 'Exact C has two scoped nonauthor reconstructions. M, general N2, X2 and original CB2D are not thereby proved. No Rethlas whole-target or Horizon/Lean verification.',
    'provenance_limits': 'First reports and visible dispatches are hashed. Protected transport is not plaintext-attested. R2 initial read output was not separately captured; its later recheck is a later actual call. R001 missing early plaintext remains missing.'
}
(R / 'FINAL_PACKET_AUDIT.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'all_assembly_checks_pass': checks_pass, 'flags': flags,
                  'manifest_files': len(native_checks), 'frozen_inputs': len(frozen_checks),
                  'independent_reports': reports}, ensure_ascii=False))
assert checks_pass
