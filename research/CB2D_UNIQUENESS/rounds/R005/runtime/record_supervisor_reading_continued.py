"""Record full public mathematical reads completed by the outer root, after the reads."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
P = R / 'native/generation/results/cb2d/CB2D-R001-20261016'
paths = [
    'reviews/corner_scope/R1/FIRST_REPORT.md',
    'reviews/corner_scope/R2/FIRST_REPORT.md',
    'math/M_GLOBAL_ACTION_REGULARIZATION_SCREEN_005.md',
    'lanes/A/FULL_SOURCE_PRODUCT_AND_CYCLE_004.md',
]
rows = []
for relative in paths:
    data = (P / relative).read_bytes()
    rows.append({'path': 'results/cb2d/CB2D-R001-20261016/' + relative,
                 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
                 'reading_scope': 'Full public mathematical body read by outer supervisor/root.'})
out = R / 'SUPERVISOR_READING_CONTINUED.json'
assert not out.exists()
out.write_text(json.dumps({
    'recorded_at_utc': datetime.now(timezone.utc).isoformat(),
    'timestamp_meaning': 'Recorded after complete reads; not fabricated per-read times.',
    'reader_status': 'Root is an author of the new C mechanism, not a third independent reviewer.',
    'records': rows,
    'read_output_correction': 'The first four-file batch output was truncated globally. Both complete FIRST_REPORT files were subsequently returned and read separately without truncation. The two shorter mathematical files were complete in the first output.',
    'claim_scope': 'Both independent first reports support only the exact frozen C v2 hash. M, general N2, X2 and the original target remain unresolved. The new source-product and action screens remain author work.',
    'navigation_note': 'A guessed runtime/PROGRESS.json read failed. rg found the actual PROGRESS.md, which was then read. The failed path is not a mathematical read.'
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'records': len(rows), 'receipt': str(out)}))
