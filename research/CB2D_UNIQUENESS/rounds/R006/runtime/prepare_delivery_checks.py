"""Prepare R006 read-only isolation checks; no publication or stop action."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R = Path(__file__).resolve().parent
source = R.parent.parent / 'R005/runtime/audit_isolation.py'
dest = R / 'audit_isolation.py'
assert not dest.exists()
data = source.read_bytes()
text = data.decode('utf-8').replace('R001-R004', 'R001-R005').replace('R005', 'R006')
text = text.replace('3211eaaa6a287d20c820cb15e80181d4aa9da02c', 'c1a8552dfc72addae57bdc91335dfcf1fbbaa20c')
text = text.replace('range(1,5)', 'range(1,6)').replace('MATHEMATICAL_TARGETS.md', 'REVIEW_AND_TARGET.md')
dest.write_text(text, encoding='utf-8', newline='\n')
record = {'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'purpose': 'Only prepare a read-only prior-round/fixed-input audit; no mathematical verdict or early-stop decision.',
    'source': source.relative_to(R.parents[4]).as_posix(),
    'source_sha256': hashlib.sha256(data).hexdigest(),
    'destination': dest.name, 'destination_sha256': hashlib.sha256(dest.read_bytes()).hexdigest(),
    'changes': ['Audit all R001 through R005 against the R006 preflight snapshot', 'Check exact R006 task commit and three input filenames', 'Write only R006 runtime audit']}
(R / 'DELIVERY_CHECK_PREPARATION.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(record, ensure_ascii=False))
