import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
p=Path('control/launch-20261021/N_STRONG_ANALYTIC_GATE_RELEASE.json')
d=json.loads(p.read_text())
base=Path('workers/stage11a/results/launch-20261021/N_STRONG_ANALYTIC_FULL_FIBER')
assert hashlib.sha256((base/'S.md').read_bytes()).hexdigest()==d['author_statement_sha256']
assert hashlib.sha256((base/'P.md').read_bytes()).hexdigest()==d['author_proof_sha256']
card=Path('control/launch-20261021/N_STRONG_ANALYTIC_FULL_FIBER_INDEPENDENT_REVIEW.md')
assert 'ADVICE_ONLY_NO_CARRYING_GAP_FOUND' in card.read_text()
assert 'PREPARATION_COMPLETE / FINAL_A22_PUBLICATION_PENDING' not in card.read_text()
assert d['release'] is False
d['release']=True
d['released_utc']=datetime.now(timezone.utc).isoformat()
d['independent_review_sha256']=hashlib.sha256(card.read_bytes()).hexdigest()
d['reason']='Main read final complete135-line sub59 whole integration review and complete final author S/RESULT/SOURCE_SCOPE/change/report; no unresolved carrying or source-access issue. Exact final S/P freshly hash checked. Current single verifier slot is free, all other proof tasks author-only. Authorizes only this one whole unchanged object after b13 own full preparation/self-audit and both required bindings; not acceptance.'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(p.read_text())
