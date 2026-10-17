"""Record completed public-body reads; never infer missing read timestamps."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
P = R / 'native/generation/results/cb2d/CB2D-R001-20261016'
names = [
    'lanes/B/M010_COMPLEX_ANNIHILATOR_INVERSE.md',
    'lanes/C/FINITE_DISK_COMPARISON_AND_ROUTE_DECISION_015.md',
    'math/M_LOCAL_HARDY_GLOBAL_TRANSFER_010.md',
    'reviews/corner_scope/ROOT_ADJUDICATION.md',
    'DEPENDENCIES.md', 'RESULT.md', 'RESUME.md', 'SYNTHESIS_002.md',
    'CASE_COVERAGE.md', 'FIRST_OPEN_ARROW.md', 'NEW_RELATION.md',
]
rows = []
for name in names:
    data = (P / name).read_bytes()
    rows.append({'path': name, 'bytes': len(data),
                 'sha256': hashlib.sha256(data).hexdigest(),
                 'scope': 'Full public mathematical body read by the outer root.'})
out = R / 'SUPERVISOR_READING_FINAL.json'
assert not out.exists()
out.write_text(json.dumps({
    'recorded_at_utc': datetime.now(timezone.utc).isoformat(),
    'timestamp_meaning': 'Post-read record, not invented individual read times.',
    'reader_status': 'Root contributed to C; this is not a third independent review.',
    'records': rows,
    'navigation_limit': 'An attempted lanes/B/B010_COMPLEX_ANNIHILATOR_INVERSE.md read failed. rg found the actual M010 filename, which was then read completely. The failed path is not counted.',
    'decision': 'The complete C chain retains its exact frozen dual-review scope. C015 reconstructs M010 and executes cutoff/basepoint tests; its concrete residuals support the early CHECKPOINT conditions, not a claim that all future methods are impossible.',
    'scope': 'C is informally proved in its stated hypothetical strict-nesting scope. M, N2, X2 and original CB2D remain unproved. New M manuscripts are author work, not covered by the C reviews.'
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'receipt': str(out), 'full_reads': len(rows)}))
