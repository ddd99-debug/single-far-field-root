"""Bind already-read C102 sources; no math, model, Goal or remote call."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T007'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def save(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                    encoding='utf-8', newline='\n')

mathematical = '''RESULT.md
STATEMENT.md
PROOF.md
ACTUAL_INFINITE_STATE.md
TAIL_AND_CORE.md
CONSTANTS_AND_ENDPOINT_BUDGET.md
ATTEMPTS_AND_FAILURES.md
DEPENDENCY_SCOPE.md
REUSE_MAP.md
REVIEW_COVERAGE.md
FINAL_SCOPE_CLARIFICATION_001.md
COMPUTATION_ACCOUNT.md
RESUME.md
PAUSE_HANDOFF.md
ROLE_REGISTRY.md
ROLE_EXPOSURE.md
REQUEST_RECORD.md
lead/ACTUAL_SOURCE_AND_REDUCTION_001.md
lead/FLUX_CHART_RENORMALIZATION_TEST_001.md
lead/PHYSICAL_FLUX_RANGE_COUNTERTEST_001.md
lead/SOURCE_READ_AND_CERTIFICATE_SCOPE_001.md
lead/MECHANISM_CHECKPOINT_001.md
authors/A/PROOF.md
authors/A/CENTERED_TAIL_TEST.md
authors/A/SOURCE_MULTIPLIER_TEST.md
authors/A/RESULT.md
authors/A/ATTEMPTS_AND_FAILURES.md
authors/A/DEPENDENCY_SCOPE.md
authors/A/RUN_RECORD.md
authors/B/FLUX_AND_CENTER_RECONSTRUCTION.md
authors/B/SOURCE_SPECIFIC_LOCAL_ESTIMATE.md
authors/B/ACTUAL_SOURCE_CORE_TEST.md
authors/B/SOURCE_LAMBDA_CLOSURE_TEST.md
authors/B/LOCAL_SELECTION_SCOPE_ADDENDUM.md
authors/B/RESULT.md
authors/B/EVIDENCE_STATUS.md
authors/B/ATTEMPTS_AND_FAILURES.md
authors/B/DEPENDENCY_SCOPE.md
authors/C/STATEMENT.md
authors/C/PROOF.md
authors/C/TWOWALL_ORDERING_TEST.md
authors/C/RESULT.md
authors/C/ATTEMPTS_AND_FAILURES.md
authors/C/DEPENDENCY_SCOPE.md
authors/C/evidence/REQUEST_RECORD.md
authors/C/computations/check_moment_polynomial.ps1
authors/C/computations/check_moment_polynomial_v2.ps1
evidence/math_text_aliases/C_polynomial_failed.receipt.txt
evidence/math_text_aliases/C_polynomial_success.receipt.txt'''.splitlines()
metadata = '''FINAL_READY.json
ARCHIVE_BOUNDARY.json
evidence/ACCOUNT_CORRECTION_BINDING.json
evidence/AUTHOR_A_REQUEST.json
evidence/AUTHOR_B_REQUEST.json
evidence/AUTHOR_C_REQUEST.json'''.splitlines()
rows = []
for category, names in [('complete mathematical text/scope read', mathematical),
                        ('complete operational metadata read; not mathematical acceptance', metadata)]:
    for name in names:
        raw = (P / name).read_bytes()
        raw.decode('utf-8')
        rows.append({'path': name, 'bytes': len(raw), 'sha256': sha(raw),
                     'reading_scope': category})
save(A / 'runtime/ROOT_CURRENT_SOURCE_REVIEW.json', {
    'schema': 'c102-root-current-source-read-binding-v1',
    'at_utc': datetime.now(timezone.utc).isoformat(),
    'reviewed_by': 'root_adjudicator',
    'complete_main_derivations_and_scope_read': True,
    'files': rows,
    'review_type': 'Root source and contribution checks; not independent theorem acceptance',
    'no_unlisted_full_read_claim': True,
    'large_integrity_json': 'Selected structure/hash checked only; not full-text review',
    'old_mathematical_scope': 'Directed exact dependencies read; not recertification of all old global claims',
    'current_fresh_requests': 0, 'current_independent_reports': 0,
    'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'SC_contract_correction': 'SC separately requires path connected material and trivial pi_1 with connected exterior; no assumed connected-boundary hypothesis or homology inference.'})

fail_path = A / 'runtime/ROOT_OPERATIONAL_FAILURES.json'
raw = fail_path.read_bytes()
save_path = A / 'runtime/ROOT_OPERATIONAL_FAILURES_PRE_SCOPE_CORRECTION.json'
assert not save_path.exists()
save_path.write_bytes(raw)
fail = json.loads(raw)
fail['items'].append({
    'operation': 'Pre-finalization CB/SC target prose audit',
    'result': 'A new target-contract draft ambiguously described SC as additional to CB. Compared against the actual unchanged Goal and corrected before freezing the archive.',
    'effect': 'SC remains a separate full class. No Goal, frozen proof, accepted evidence or mathematical theorem was changed.',
    'preserved_current_draft_sha256': sha((A / 'runtime/TARGET_CONTRACT_PRE_SCOPE_CORRECTION.md').read_bytes()),
    'corrected_contract_sha256': sha((A / 'TARGET_CONTRACT.md').read_bytes())})
fail_path.write_text(json.dumps(fail, ensure_ascii=False, indent=2) + '\n',
                     encoding='utf-8', newline='\n')
print(json.dumps({'bound_read_files': len(rows), 'root_review_only': True,
                  'independent_acceptance': False, 'new_model_or_remote_request': False}))
