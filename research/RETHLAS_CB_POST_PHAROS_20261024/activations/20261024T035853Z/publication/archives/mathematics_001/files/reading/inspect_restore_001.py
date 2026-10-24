from pathlib import Path
from datetime import datetime,timezone
from collections import Counter,defaultdict
import json,hashlib,sys

root=Path('/home/ddd/src/Pharos/runtime/ops/pause-upload-20261023T163013Z/restored-paused-20261023t163013z').resolve()
manifest=Path('/mnt/g/RH_A01_20260908_001/.runtime/cb_post_pharos_20261024_consumption/MANIFEST.json')
out=Path('/mnt/g/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z/reading')
entries=json.loads(manifest.read_bytes())['entries']
unique={};counts=Counter();errors=[];rows=[]
for i,e in enumerate(entries):
 p=(root/e['logical_path']).resolve()
 assert p.is_relative_to(root)
 h=hashlib.sha256();size=0
 try:
  with p.open('rb') as f:
   for b in iter(lambda:f.read(1024*1024),b''):h.update(b);size+=len(b)
  match=size==e['bytes'] and h.hexdigest()==e['sha256']
  if not match:errors.append(dict(path=e['logical_path'],expected=e['sha256'],actual=h.hexdigest(),bytes=size))
 except Exception as ex:
  match=False;errors.append(dict(path=e['logical_path'],error=str(ex)))
 dim=3 if '/cb-uniqueness-' in e['logical_path'] else 2 if '/sff2d-connected/' in e['logical_path'] else 0
 ext=p.suffix.lower();counts[(dim,ext)]+=1
 row=dict(source_commit='4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f',logical_path=e['logical_path'],repository_path=e['repository_path'],bytes=e['bytes'],sha256=e['sha256'],dimension=dim,canonical_content_id=e['sha256'],restored_bytes_verified=match,status='UNREAD',classification='NEEDS_CLASSIFICATION',read_basis=None)
 rows.append(row)
 u=unique.setdefault(e['sha256'],dict(sha256=e['sha256'],bytes=e['bytes'],representative=e['logical_path'],dimension=dim,logical_paths=[],ext=ext));u['logical_paths'].append(e['logical_path'])
 if (i+1)%5000==0:print(json.dumps(dict(checked=i+1,errors=len(errors))),flush=True)
with (out/'READ_MANIFEST_INITIAL.jsonl').open('w',encoding='utf8') as f:
 for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
(out/'UNIQUE_CONTENT_INITIAL.json').write_text(json.dumps(list(unique.values()),ensure_ascii=False,indent=2)+'\n')
stats=dict(at=datetime.now(timezone.utc).isoformat(),manifest_sha256=hashlib.sha256(manifest.read_bytes()).hexdigest(),logical_files=len(entries),logical_bytes=sum(e['bytes'] for e in entries),unique_contents=len(unique),unique_bytes=sum(e['bytes'] for e in unique.values()),duplicate_paths=len(entries)-len(unique),errors=errors,hash_verification_is_not_reading=True,full_read_count=0,by_extension=[dict(dimension=d,ext=e,count=n) for (d,e),n in counts.most_common()],unique_largest=sorted(unique.values(),key=lambda e:-e['bytes'])[:20])
(out/'RESTORE_VERIFICATION_001.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in stats.items() if k not in ('unique_largest','by_extension')},ensure_ascii=False),flush=True)
print(json.dumps(dict(by_extension=stats['by_extension'][:30],largest=[{k:v for k,v in e.items() if k!='logical_paths'} for e in stats['unique_largest']]),ensure_ascii=False),flush=True)
