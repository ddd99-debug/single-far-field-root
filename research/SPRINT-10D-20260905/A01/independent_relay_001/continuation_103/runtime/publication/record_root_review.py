"""Bind root's actual reads of this stage's mathematics; no acceptance by copying.

Run only after all listed final source and service files have actually been read.
The root contributed source-center mathematics and is NOT an independent reviewer.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T008'
names = [
    'submission02/STATEMENT.md', 'submission02/PROOF.md',
    'submission02/DEPENDENCY_SCOPE.md', 'submission02/BINDING.json',
    'reviews/R1/REPORT.md', 'reviews/R1/EXPOSURE.md',
    'reviews/R2/REPORT.md', 'reviews/R2/EXPOSURE.md',
    'authors/A/COMPLEX_PARAMETER_AUDIT.md',
    'authors/A/ATTAINED_STATE_TAIL_TEST.md',
    'authors/A/SPECTRAL_CHART_SOURCE_REJECTION.md',
    'authors/A/MODULUS_DERIVATIVE_ADDENDUM.md',
    'authors/B/CORE_RANK_AND_CROSSING.md',
    'authors/B/ACTUAL_POSITIVE_PHASE_TEST.md',
    'authors/B/PHASE_CONSTANT_ROW_ADDENDUM.md',
    'authors/B/SEED_V_NEIGHBORHOOD.md',
    'authors/C/CONTINUUM_PASSAGE.md', 'authors/C/PHYSICAL_ESCAPE_TEST.md',
    'lead/ACTUAL_SECOND_VARIATION_001.md',
    'lead/CENTER_ACCELERATION_SCOPE_002.md',
    'lead/CENTER_ACCELERATION_ERRATUM_003.md',
    'lead/FIXED_WALL_SOURCE_CENTER_TEST_001.md',
    'RESULT.md', 'STATEMENT.md', 'PROOF.md', 'RESUME.md',
    'BASELINE_DOMAIN.md', 'EXACT_ZERO_CONTROL_SET.md',
    'CORE_RANK_AND_CROSSING.md', 'FULL_TAIL_AND_GEOMETRY_BUDGET.md',
    'DEPENDENCY_SCOPE.md', 'REUSE_MAP.md', 'REVIEW_COVERAGE.md',
    'ATTEMPTS_AND_FAILURES.md', 'COMPUTATION_ACCOUNT.md',
    'PAUSE_HANDOFF.md', 'EVIDENCE_STATUS.md', 'STATE_DELTA.json',
    'evidence/LOCAL_ONLY_ARTIFACTS.json', 'FINAL_READY.json',
]
assert len(sys.argv) >= 2, 'Supply the actual, fully read service return path.'
names.extend(sys.argv[1:])
rows = []
for name in names:
    source = (P / name).resolve()
    assert source.is_relative_to(P.resolve())
    raw = source.read_bytes()
    rows.append({'path': name, 'bytes': len(raw),
                 'sha256': hashlib.sha256(raw).hexdigest()})
value = {'schema': 'c103-root-final-mathematical-read-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'reviewed_by': 'root_adjudicator',
    'root_is_independent_nonauthor': False,
    'root_contribution': 'Complete source-center escape closure and exact seed spectral diagnostics; separately reconstructed by the native authors before freezing submission02.',
    'complete_selected_proof_and_both_independent_first_reports_read': True,
    'truncated_displays_recovered': [
        'R2 REPORT section 6 reread in full',
        'B CORE_RANK_AND_CROSSING missing section-5 ending reread in full'],
    'reviewed_native_files': rows,
    'reviewed_reports': [r for r in rows if r['path'] in (
        'reviews/R1/REPORT.md', 'reviews/R2/REPORT.md')],
    'scope': 'Submission02 restricted mirror-wall physical obstruction only; remaining calculations are AUTHOR_RESEARCH or OLD_LOCAL as explicitly marked.',
    'first_open_arrow': 'Protected attained reflection-breaking complete zero-control state set beyond old SECTION with source-specific core/tail and cumulative positive-width/geometry estimates.',
    'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'fresh_acceptance_not_inferred_from_independent_reports_or_process_exit': True,
    'formalization': 'NOT_FORMALIZED', 'canonical_write': False}
target = A / 'runtime/ROOT_FINAL_REVIEW_READ.json'
assert not target.exists(), 'Preserve earlier final adjudication.'
target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                  encoding='utf-8', newline='\n')
print(json.dumps({'files': len(rows), 'report_count': len(value['reviewed_reports']),
    'receipt_sha256': hashlib.sha256(target.read_bytes()).hexdigest()}))
