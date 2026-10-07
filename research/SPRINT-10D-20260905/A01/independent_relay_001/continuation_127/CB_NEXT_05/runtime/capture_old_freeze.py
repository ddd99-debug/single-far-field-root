"""Read-only exact previous archive/source preservation snapshot."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
r=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001'); repo=Path('G:/RH_A01_20260908_001/publication')
old=r/'continuation_126/CB_NEXT_04'; b=r/'continuation_127/CB_NEXT_05'
load=lambda p:json.loads(p.read_bytes()); sha=lambda raw:hashlib.sha256(raw).hexdigest()
rows=[]
for row in load(old/'runtime/publication/ALLOWLIST.json')['files']:
    p=repo/row['path']; raw=p.read_bytes(); assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],str(p)
    rows.append({'path':str(p),'bytes':len(raw),'sha256':sha(raw),'scope':'prior exact uploaded archive'})
for row in load(old/'ARCHIVE_CURATION.json')['copies_byte_exact']:
    p=Path(row['source']); raw=p.read_bytes(); assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],str(p)
    rows.append({'path':str(p),'bytes':len(raw),'sha256':sha(raw),'scope':'prior actual copied source'})
record={'schema':'cb-next-05-prior-freeze-start-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'mathematical_baseline':'ec49becfbe138541919e085ee870964d8641fa9c','files':rows,'all_bytes_match':True,'source_write':False,'semantic_acceptance':False}
out=b/'runtime/PRIOR_FREEZE_START.json'; assert not out.exists();out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'observed_utc':record['observed_utc'],'old_archive_files':sum(x['scope']=='prior exact uploaded archive' for x in rows),'old_copied_sources':sum(x['scope']=='prior actual copied source' for x in rows),'all_bytes_match':True,'old_sources_written':False},indent=2))
