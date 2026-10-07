"""Copy the existing exact diagnostic review for this stage; no review is run here."""
from pathlib import Path
import hashlib, json

H = Path(__file__).resolve().parent
R = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
src = R / 'continuation_122/CB_4H/resume_bridge001/runtime/publication/review_exact_whitespace.py'
dst = H / 'review_exact_whitespace.py'
assert not dst.exists()
raw = src.read_bytes()
text = raw.decode('utf-8')
old = 'H=Path(__file__).resolve().parent; A=H.parents[1]; REPO=A.parents[6]'
assert text.count(old) == 1
text = text.replace(old, "H=Path(__file__).resolve().parent; REPO=Path('G:/RH_A01_20260908_001/publication')")
text = text.replace('c122-whitespace-adjudication-v1', 'cb-next-01-whitespace-adjudication-v1')
text = text.replace('exact pinned C122 archive blob', 'exact pinned CB-NEXT-01 archive blob')
dst.write_bytes(text.encode('utf-8'))
receipt = {'old_source': str(src), 'old_sha256': hashlib.sha256(raw).hexdigest(),
           'new_source': str(dst), 'new_sha256': hashlib.sha256(dst.read_bytes()).hexdigest(),
           'changes': ['current absolute repository', 'current diagnostic schema', 'current stage label'],
           'diagnostics_reviewed_or_approved': False, 'old_source_modified': False,
           'remote_actions': 0, 'guard_relaxation': False}
(H / 'WHITESPACE_ADAPTATION.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8', newline='\n')
print(json.dumps(receipt, indent=2))
