from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
base=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008')
out=base/'operator_countermodel_review/v2'
snap=out/'initial_author_snapshots'
snap.mkdir(exist_ok=True)
items=[]
for name in ['INFINITE_BASELINE_PROOF.md','INFINITE_BASELINE_STATEMENT.md']:
 p=base/'operator_countermodel'/name
 data=p.read_bytes()
 dest=snap/name
 if dest.exists():
  assert dest.read_bytes()==data, 'Refusing to overwrite differing snapshot'
 else: dest.write_bytes(data)
 items.append(dict(path=str(p),snapshot=str(dest.relative_to(out)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
manifest=dict(captured_at=datetime.now(timezone.utc).isoformat(),scope='Initial complete author v2 read; no native request, Git action, or author-source mutation',sources=items)
p=out/'INITIAL_READ_BINDINGS.json'
assert not p.exists()
p.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(manifest,ensure_ascii=False,indent=2))
