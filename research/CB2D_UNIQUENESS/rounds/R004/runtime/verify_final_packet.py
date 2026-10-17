"""Byte integrity of the stopped R004 packet; not a mathematical certificate."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R/'native/generation'
P = G/'results/cb2d/CB2D-R001-20261016'

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

ACTIVE = R/read(R/'CURRENT_EXECUTION_ATTEMPT.json')['relative_path']
assert (ACTIVE/'NATIVE_PROCESS_STOP.json').is_file(), 'Current execution has not stopped.'
required = ['RESULT.md', 'RESUME.md', 'DEPENDENCIES.md', 'PROOF.md',
            'MANIFEST.json', 'CASE_COVERAGE.md', 'FIRST_OPEN_ARROW.md',
            'SYNTHESIS_001.md', 'reviews/ROOT_ADJUDICATION.md']
assert all((P/name).is_file() for name in required)
manifest = read(P/'MANIFEST.json')
compiled = (P/'PROOF.md').read_bytes()
original = (G/'data/cb2d/CB2D-R001-20261016.md').read_bytes()
native_checks = []
for row in manifest['files']:
    source = P/row['path']
    assert source.resolve().is_relative_to(P.resolve()), source
    data = source.read_bytes()
    native_checks.append({'path': row['path'], 'bytes_match': len(data) == row['bytes'],
                          'hash_matches': sha(data) == row['sha256'].lower()})
compiled_row = next(row for row in manifest['files'] if row['path'] == 'PROOF.md')
parts = []
proof_names = {'math/M_ACTUAL_MODAL_OFFSET_001_v2.md', 'math/M_NO_AFFINE_COMMON_COMPONENT_002_v2.md'}
for row in [row for row in manifest['files'] if row['path'] in proof_names]:
    source = P/row['path'].replace('\\', '/')
    assert source.resolve().is_relative_to(G.resolve()), source
    data = source.read_bytes()
    parts.append({'path': row['path'], 'expected_sha256': row['sha256'],
        'actual_sha256': sha(data), 'bytes_equal_manifest': len(data) == row['bytes'],
        'hash_matches': sha(data) == row['sha256'].lower(),
        'full_source_bytes_present_in_compendium': data in compiled})

fm_path = P/'reviews/source_affine/FROZEN_MANIFEST.json'
fm = read(fm_path)
rows = fm if isinstance(fm, list) else fm['files']
if isinstance(rows, dict):
    rows = [dict(value, path=key) for key, value in rows.items()]
assert len(rows) == 8
frozen = []
for row in rows:
    source = G/row['path']
    assert source.resolve().is_relative_to(G.resolve()), source
    data = source.read_bytes()
    frozen.append({'source': row['path'], 'hash_matches': sha(data) == row['sha256'].lower(),
                   'bytes_match': len(data) == row['bytes']})

reports = []
for role, expected in [('R1', 'f6df5797ff1cbaf6cf6351734dd1edeee84107dbdd6fbfbed015466977eb1f42'),
                       ('R2', '5452f1bca0dca400bfaca8912b68230fe13e045a5f3e6713a7fcbe5c2da4451d')]:
    receipt = read(P/f'reviews/source_affine/{role}/FIRST_REPORT_FREEZE.json')
    source = G/receipt['path']
    data = source.read_bytes()
    reports.append({'role': role, 'path': receipt['path'], 'sha256': sha(data),
        'bytes': len(data), 'bytes_match': len(data) == receipt['bytes'],
        'hash_matches': sha(data) == receipt['sha256'].lower() == expected,
        'frozen_at_utc': receipt['frozen_utc'], 'evidence_level': 'NONAUTHOR_MODEL_AUDIT_ONLY'})

logs = [R/'VERIFIER_SERVER.log'] + list((R/'attempts').glob('*/VERIFIER_SERVER.log'))
log_checks = [{'path': path.relative_to(R).as_posix(),
    'post_verify_count': sum('POST /verify' in line for line in
        path.read_text(encoding='utf-8', errors='replace').splitlines())}
    for path in logs if path.is_file()]
result = (P/'RESULT.md').read_text(encoding='utf-8-sig')
resume = (P/'RESUME.md').read_text(encoding='utf-8-sig')
audit = read(R/'DISPATCH_AUDIT.json')
evidence = {
    'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'verification_kind': 'Byte integrity and declared scope flags; not proof verification.',
    'current_execution_attempt': ACTIVE.relative_to(R).as_posix(),
    'current_native_stop': read(ACTIVE/'NATIVE_PROCESS_STOP.json'),
    'compendium_sha256_matches': sha(compiled) == compiled_row['sha256'].lower(),
    'original_problem_sha256_matches': sha(original) == '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876',
    'original_problem_matches_fixed_baseline': sha(original) == '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876',
    'complete_original_problem_bytes_present': original in compiled,
    'native_manifest_checks': native_checks,
    'parts': parts, 'frozen_review_inputs': frozen, 'first_report_freeze_checks': reports,
    'result_explicitly_unresolved': 'UNRESOLVED' in result and 'NOT_COVERED' in result,
    'final_resume_not_old_MCP_checkpoint': 'Resume after MCP gate correction' not in resume,
    'verified_blueprint_absent': not (P/'blueprint_verified.md').exists(),
    'owned_verifier_logs': log_checks,
    'all_substantive_saved_dispatch_hashes_match': all(x['saved_file_hash_matches'] for x in audit['ledger_records']),
    'all_collaboration_dispatches_associated': not audit['unassociated_dispatch_calls'] and
        not any(x.get('temporal_match') is False for x in audit['dispatch_time_associations']),
    'provenance_limit': 'B recorded six progress comments late. Saved substantive prompts and temporal interface matches do not attest plaintext equality of protected transport.',
    'limits': 'Two scoped independent model reconstructions do not verify N2, X2 or the full original target. No whole-target Rethlas or Horizon/Lean verification.'
}
flags = ['compendium_sha256_matches', 'original_problem_sha256_matches',
    'original_problem_matches_fixed_baseline', 'complete_original_problem_bytes_present',
    'result_explicitly_unresolved', 'final_resume_not_old_MCP_checkpoint',
    'verified_blueprint_absent', 'all_substantive_saved_dispatch_hashes_match',
    'all_collaboration_dispatches_associated']
evidence['all_assembly_checks_pass'] = (all(evidence[key] for key in flags) and len(parts) == 2
    and bool(native_checks) and all(x['hash_matches'] and x['bytes_match'] for x in native_checks)
    and all(x['hash_matches'] and x['bytes_equal_manifest'] and x['full_source_bytes_present_in_compendium'] for x in parts)
    and all(x['hash_matches'] and x['bytes_match'] for x in frozen + reports)
    and bool(log_checks) and all(x['post_verify_count'] == 0 for x in log_checks))
(R/'FINAL_PACKET_AUDIT.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({key: value for key, value in evidence.items() if key not in {'parts', 'frozen_review_inputs', 'native_manifest_checks'}}, ensure_ascii=False))
assert evidence['all_assembly_checks_pass']
