"""Pin actual root reads after the final native seal; root is an author.

Additional arguments identify final readiness/inventory records actually inspected.
Earlier complete reads are pinned by unchanged exact read receipts, not reaccepted.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T009'
assert json.loads((A / 'runtime/native_execution_001/PROCESS_EXIT.json').read_bytes())['exit_code'] == 0
packet = json.loads((A / 'runtime/ROOT_PACKET02_READ_001.json').read_bytes())
reports = json.loads((A / 'runtime/ROOT_INDEPENDENT_REPORT_READ_002.json').read_bytes())
names = [r['path'] for r in packet['files']] + [r['path'] for r in reports['reports']]
for row in packet['files'] + reports['reports']:
    assert hashlib.sha256((P / row['path']).read_bytes()).hexdigest() == row['sha256']
names += ['RESULT.md', 'RESUME.md', 'BASELINE_DOMAIN.md', 'ACTUAL_STATE_REGION.md',
    'JOINT_SPECTRAL_RADIATION_SYSTEM.md', 'FULL_TAIL_AND_GEOMETRY_BUDGET.md',
    'ATTEMPTS_AND_FAILURES.md', 'DEPENDENCY_SCOPE.md', 'REUSE_MAP.md',
    'ROUTE_SELF_REVIEW.md', 'PAUSE_HANDOFF.md', 'STATE_DELTA.json',
    'DEPENDENCY_GRAPH.mmd', 'COMPUTATION_ACCOUNT.md', 'COMPUTATION_FINAL_ADDENDUM.md',
    'EVIDENCE_STATUS.md', 'REVIEW_RETURN_ADDENDUM_001.md',
    'verification/RETURN_001.json', 'verification/ARGUMENT_BINDING_001.json',
    'reviews/R1/FIRST_REPORT_FREEZE.json', 'reviews/R2/REVIEW_BINDING.json',
    'reviews/R2/REVIEW_READBACK.json', 'reviews/R2/PUBLICATION_LOG.json',
    'MATHEMATICAL_EVIDENCE_BINDING.json'] + sys.argv[1:]
rows = []
for name in sorted(set(names)):
    source = (P / name).resolve()
    assert source.is_relative_to(P.resolve())
    raw = source.read_bytes()
    rows.append({'path': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
value = {'schema': 'c104-root-final-mathematical-read-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'reviewed_by': 'root_adjudicator', 'root_is_independent_nonauthor': False,
    'root_contribution': 'Written physical monopole comparison, center-inference correction and complete radial asymptotic input; native authors independently reconstructed the frozen packet.',
    'complete_selected_proof_and_both_independent_first_reports_read': True,
    'earlier_complete_read_receipts': ['ROOT_PACKET02_READ_001.json', 'ROOT_INDEPENDENT_REPORT_READ_002.json'],
    'truncated_displays_recovered': packet['truncated_display_recovered'],
    'reviewed_native_files': rows,
    'reviewed_reports': [r for r in rows if r['path'] in {x['path'] for x in reports['reports']}],
    'scope': 'Exact local physical cost theorem; old-section application conditional. No new state, nonlinear continuation, core-feasibility, normal-R or endpoint theorem.',
    'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'fresh_acceptance_not_inferred_from_independent_reports_or_process_exit': True,
    'formalization': 'NOT_FORMALIZED', 'canonical_write': False}
target = A / 'runtime/ROOT_FINAL_REVIEW_READ.json'
assert not target.exists()
target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'files': len(rows), 'report_count': len(value['reviewed_reports']), 'receipt_sha256': hashlib.sha256(target.read_bytes()).hexdigest()}))
