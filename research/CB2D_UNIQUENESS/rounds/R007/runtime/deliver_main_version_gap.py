from pathlib import Path
import json, hashlib, datetime, shutil
R=Path(__file__).resolve().parents[1]
G=R/'native/generation'
rows=[]
for source,rel in [(R/'reviews/reference/frozen_v1','input/inbox/A002_EARLIER_FROZEN'),(R/'reviews/reference/author_final_delta','input/inbox/A002_FINAL_DELTA')]:
 dest=G/rel
 assert not dest.exists(),dest
 shutil.copytree(source,dest)
 for p in sorted(dest.rglob('*')):
  if p.is_file():rows.append({'path':p.relative_to(G).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
supp=R/'delivery/native_main_handoff_003';assert not supp.exists();supp.mkdir(parents=True)
for name in ['SOURCE_REQUESTS_003.md','HANDOFF_MANIFEST_003.json']:
 p=G/'runtime'/name;b=p.read_bytes();(supp/name).write_bytes(b)
 rows.append({'preserved_request_or_handoff':name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
(R/'runtime/MAIN_VERSION_GAP_DELIVERY.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reason':'Prospectively supply exact earlier A002 and actual delta requested by original main in stage003. Its previous read limitation remains in the immutable confluence; no historical full-read record is invented.','main_stage003_complete':(R/'runtime/dispatches/MAIN_003/COMPLETION.json').exists(),'files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'supplied_files_and_preserved_receipts':len(rows)}))
