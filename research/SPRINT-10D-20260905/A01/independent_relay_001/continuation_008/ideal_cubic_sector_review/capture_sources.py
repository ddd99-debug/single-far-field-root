from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
sys.stdout.reconfigure(encoding='utf-8')
b=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_008')
src=b/'ideal_cubic_sector'; out=b/'ideal_cubic_sector_review'
snap=out/'author_snapshots'; snap.mkdir(exist_ok=True)
raw=(src/'FREEZE_MANIFEST.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='d6509424641e6ebff43f7235c45e332591e9560b86f049b34fe4d5ee4756ee2d'
m=json.loads(raw.decode('utf-8'))
for e in m['files']:
 p=src/e['path']; data=p.read_bytes()
 assert len(data)==e['bytes'] and hashlib.sha256(data).hexdigest()==e['sha256'], e['path']
 dest=snap/e['path']; assert dest.resolve().is_relative_to(snap.resolve())
 dest.parent.mkdir(parents=True,exist_ok=True)
 assert not dest.exists()
 dest.write_bytes(data)
(snap/'FREEZE_MANIFEST.json').write_bytes(raw)
r=out/'replay';r.mkdir(exist_ok=True)
(r/'exact_watson_checks.py').write_bytes((snap/'exact_watson_checks.py').read_bytes())
record={'captured_at':datetime.now(timezone.utc).isoformat(),'author_manifest_sha256':hashlib.sha256(raw).hexdigest(),'all_author_manifest_entries_verified':len(m['files']),'main_sha256':hashlib.sha256((snap/'IDEAL_CUBIC_SECTOR_WATSON.md').read_bytes()).hexdigest(),'scope':'Exact source snapshots and mathematical audit; working contrast snapshot is motivation only'}
(out/'SOURCE_BINDINGS.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False,indent=2))
