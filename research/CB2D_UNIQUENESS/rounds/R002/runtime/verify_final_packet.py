"""Verify R002 final mathematical assembly and frozen scoped reports by bytes."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / 'native/generation'
P = G / 'results/cb2d/CB2D-R001-20261016'
assert (R / 'NATIVE_PROCESS_STOP.json').is_file(), 'Do not audit an unfrozen live final packet.'

def sha(data):
    return hashlib.sha256(data).hexdigest()

manifest = json.loads((P / 'PROOF_MANIFEST.json').read_text(encoding='utf-8-sig'))
compiled = (P / 'PROOF.md').read_bytes()
original = (G / 'data/cb2d/CB2D-R001-20261016.md').read_bytes()
parts = []
for row in manifest['parts']:
    source = G / row['path'].replace('\\', '/')
    assert source.resolve().is_relative_to(G.resolve())
    data = source.read_bytes()
    parts.append({'path': row['path'], 'expected_sha256': row['sha256'],
                  'actual_sha256': sha(data), 'bytes_equal_manifest': len(data) == row['bytes'],
                  'hash_matches': sha(data) == row['sha256'].lower(),
                  'full_source_bytes_present_in_compendium': data in compiled})
scope = P / 'reviews/source_scope'
freeze = json.loads((scope / 'FIRST_REPORT_FREEZE.json').read_text(encoding='utf-8-sig'))
report_data = (scope / 'FIRST_REPORT.md').read_bytes()
frozen_sources = json.loads((scope / 'FROZEN_MANIFEST.json').read_text(encoding='utf-8-sig'))
verifier_log = (R / 'VERIFIER_SERVER.log').read_text(encoding='utf-8', errors='replace')
result_data = (P / 'RESULT.md').read_text(encoding='utf-8-sig')
evidence = {
    'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'verification_kind': 'Integrity and scope flags only; not a mathematical proof verdict.',
    'compendium_sha256_matches': sha(compiled) == manifest['compiled_sha256'].lower(),
    'original_problem_sha256_matches': sha(original) == manifest['original_target_sha256'].lower(),
    'complete_original_problem_bytes_present': original in compiled,
    'parts': parts,
    'frozen_L2_report_hash_matches': sha(report_data) == freeze['sha256'].lower(),
    'frozen_L2_report_bytes_match': len(report_data) == freeze['bytes'],
    'frozen_L2_report_sha256': sha(report_data),
    'result_explicitly_unresolved': 'UNRESOLVED' in result_data and 'NOT_COVERED' in result_data,
    'verified_blueprint_absent': not (P / 'blueprint_verified.md').exists(),
    'owned_verifier_post_verify_log_count': sum('POST /verify' in line for line in verifier_log.splitlines()),
    'limits': 'The native verifier access log count concerns only the owned 8193 service. Scoped independent audits and exact numerical certificates are not whole-target Rethlas or Lean verification.'
}
evidence['all_assembly_checks_pass'] = all([
    evidence['compendium_sha256_matches'], evidence['original_problem_sha256_matches'],
    evidence['complete_original_problem_bytes_present'], evidence['frozen_L2_report_hash_matches'],
    evidence['frozen_L2_report_bytes_match'], evidence['result_explicitly_unresolved'],
    evidence['verified_blueprint_absent'],
    all(row['hash_matches'] and row['bytes_equal_manifest'] and row['full_source_bytes_present_in_compendium'] for row in parts)
])
(R / 'FINAL_PACKET_AUDIT.json').write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(evidence, ensure_ascii=False))
assert evidence['all_assembly_checks_pass']
