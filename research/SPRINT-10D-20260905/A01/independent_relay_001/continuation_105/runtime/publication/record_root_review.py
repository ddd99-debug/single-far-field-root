"""Pin root's actual complete carrying reads after this native seal.

Root supplied mathematics and scope corrections; this is not a third independent
review. Prior read receipts stay exact. No Goal, model, service, Git or API call.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T010'
assert json.loads((A / 'runtime/native_execution_001/PROCESS_EXIT.json').read_bytes())['exit_code'] == 0
checkpoint = json.loads((A / 'runtime/ROOT_READ_CHECKPOINT_002.json').read_bytes())
for row in checkpoint['reviewed_files']:
    assert hashlib.sha256((P / row['path']).read_bytes()).hexdigest() == row['sha256']
names = [r['path'] for r in checkpoint['reviewed_files']]
names += [
    'RESULT.md', 'RESUME.md', 'CORE_NORMALIZATION_AND_RANK.md',
    'NONLINEAR_STEP_AND_BUDGET.md', 'DEPENDENCY_SCOPE.md',
    'ATTEMPTS_AND_FAILURES.md', 'COMPUTATION_ACCOUNT.md',
    'COMPUTATION_REPRODUCTION.md', 'LITERATURE_ACCOUNT.md',
    'REVIEW_COVERAGE.md', 'EVIDENCE_STATUS.md', 'ROLE_REGISTRY.md',
    'ROLE_EXPOSURE.md', 'ROUTE_SELF_REVIEW.md', 'PAUSE_HANDOFF.md',
    'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd', 'FINAL_READY.json',
    'LOCAL_ONLY_INVENTORY.json', 'verification01/ACTUAL_RETURN.json',
    'verification01/BINDING.json', 'verification01/REQUEST.json',
    'verification01/COMPLETION.json',
    'verification01/PROOF_WITH_DEPENDENCIES.md',
    'execution_evidence/DEPENDENCY_SCOPE_METADATA_CORRECTION_001.json',
    'authors/B/SHARP_CHORD_COMPARISON_002.md',
]
correction = json.loads((P / 'execution_evidence/DEPENDENCY_SCOPE_METADATA_CORRECTION_001.json').read_bytes())
old = (P / correction['preserved_original']).read_bytes()
new = (P / correction['file']).read_bytes()
replacement = correction['exact_replacement']
assert hashlib.sha256(old).hexdigest() == correction['old_sha256']
assert hashlib.sha256(new).hexdigest() == correction['new_sha256']
assert old.replace(replacement['old'].encode(), replacement['replacement'].encode()) == new
names.append(correction['preserved_original'])
rows = []
for name in sorted(set(names)):
    raw = (P / name).read_bytes()
    rows.append({'path': name, 'bytes': len(raw),
                 'sha256': hashlib.sha256(raw).hexdigest()})
reports = [r for r in rows if r['path'] in ['reviews/R1/REPORT.md', 'reviews/R2/REPORT.md']]
assert len(reports) == 2
binding = json.loads((A / 'runtime/ACTUAL_VERIFICATION01_BINDING.json').read_bytes())
assert binding['actual_verdict'] == 'correct'
assert binding['critical_errors'] == [] and binding['gaps'] == []
assert binding['actual_input_exact_packet_match']
assert binding['actual_content_and_structuredContent_exact_archive_match']
value = {
    'schema': 'c105-root-final-mathematical-read-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'reviewed_by': 'root_adjudicator',
    'root_is_independent_nonauthor': False,
    'root_contribution': 'Parameter regularity and actual arc-interface attacks, rational seed-phase reduction, analytic-scope checks, truncated-H1 precision and exact archive-binding metadata correction.',
    'complete_selected_proof_and_both_independent_first_reports_read': True,
    'earlier_complete_read_receipts': ['ROOT_READ_CHECKPOINT_002.json'],
    'truncated_displays_recovered': 'Complete assembled proof and both reports read in bounded chunks; packet03 exact one-phrase substitution verified. A006 large original and old optional helper displays are not claimed complete.',
    'reviewed_native_files': rows,
    'reviewed_reports': reports,
    'scope': 'Exact complete local G1: actual analytic section, normalized core, ramified zero-control arc, all tails and real finite protected step. No G2 beyond old SECTION or original-plane endpoint.',
    'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'actual_return_read': True,
    'metadata_correction_exact_nonmathematical': True,
    'fresh_acceptance_not_inferred_from_independent_reports_or_process_exit': True,
    'formalization': 'NOT_FORMALIZED', 'canonical_write': False,
}
target = A / 'runtime/ROOT_FINAL_REVIEW_READ.json'
assert not target.exists()
target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                  encoding='utf-8', newline='\n')
print(json.dumps({'files_pinned': len(rows), 'reports_pinned': len(reports),
                  'receipt_sha256': hashlib.sha256(target.read_bytes()).hexdigest()}))
