"""Record actual bounded root reads and exact current byte clarification.

This is author/adjudicator bookkeeping, not an independent mathematical review.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T010'
names = [
    'packet02/STATEMENT.md', 'packet02/PROOF.md',
    'packet02/ASSEMBLY_RECORD.md', 'packet03/STATEMENT.md',
    'packet03/PROOF.md', 'packet03/CHANGE_AND_SCOPE.md',
    'packet03/CHANGE_BINDING.json',
    'reviews/R1/REPORT.md', 'reviews/R1/EXPOSURE.md',
    'reviews/R1/REQUEST_RECORD.json',
    'reviews/R2/REPORT.md', 'reviews/R2/EXPOSURE.md',
    'reviews/R2/BINDING.json',
    'lead/FINITE_STEP_INTERPOLATION_TEST_001.md',
    'lead/POSITIVE_STATE_AND_CORE_003.md',
    'lead/FINAL_CHAIN_SELF_CHECK_004.md',
]
rows = []
for name in names:
    raw = (P / name).read_bytes()
    rows.append({'path': name, 'bytes': len(raw),
                 'sha256': hashlib.sha256(raw).hexdigest()})
changes = json.loads((P / 'packet03/CHANGE_BINDING.json').read_bytes())
for change in changes:
    old = (P / 'packet02' / change['file']).read_bytes()
    new = (P / 'packet03' / change['file']).read_bytes()
    old_phrase = change['old_phrase'].encode('utf-8')
    new_phrase = change['new_phrase'].encode('utf-8')
    assert old.count(old_phrase) == 1
    assert old.replace(old_phrase, new_phrase) == new
    assert hashlib.sha256(old).hexdigest() == change['old_sha256']
    assert hashlib.sha256(new).hexdigest() == change['new_sha256']
assert (P / 'packet02/DEPENDENCIES.md').read_bytes() == (P / 'packet03/DEPENDENCIES.md').read_bytes()
assert (P / 'packet02/SOURCE_BINDING.json').read_bytes() == (P / 'packet03/SOURCE_BINDING.json').read_bytes()
value = {
    'schema': 'c105-root-read-checkpoint-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'reviewed_by': 'root_adjudicator',
    'root_is_independent_nonauthor': False,
    'packet02_complete_proof_read': 'Five bounded complete reads before compaction; packet03 compared byte for byte with that proof and its precise domain substitution.',
    'both_independent_first_reports_complete_read': 'R1 first 105 lines plus remaining lines; R2 first 92 lines plus remaining lines. Initial combined truncated output was not relied on for completeness.',
    'exact_scope_change_verified': True,
    'reviewed_files': rows,
    'not_claimed_full_reads': ['authors/A/FINAL_AUTHOR_MATH_PACKET_006.md (large initial display truncated; carrying parts003/004 and complete assembled proof read)'],
    'mathematical_scope': 'Candidate G1 with complete local branch and positive-state finite step only; G2 and original CB/SC unresolved.',
    'actual_service_verdict_inferred': False,
    'formalization': 'NOT_FORMALIZED',
    'new_model_Goal_service_Git_or_remote_requests': 0,
}
target = A / 'runtime/ROOT_READ_CHECKPOINT_002.json'
assert not target.exists()
target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                  encoding='utf-8', newline='\n')
print(json.dumps({'files_pinned': len(rows), 'scope_change_exact': True,
                  'receipt_sha256': hashlib.sha256(target.read_bytes()).hexdigest()}))
