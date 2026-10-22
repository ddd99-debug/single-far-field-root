"""Copy exact, already saved R017 material into one isolated role; never replace."""
from pathlib import Path
import sys,json,shutil,hashlib,datetime
R=Path(__file__).resolve().parents[1]
role,tag,*sources=sys.argv[1:]
assert role in {'main','P','C','R','R1','R2'} and tag.replace('_','').isalnum()
dst=R/'native'/('generation' if role=='main' else role)/'input/inbox'/tag
assert not dst.exists()
dst.mkdir(parents=True)
items=[]
for name in sources:
 p=(R/name).resolve();assert p.is_relative_to(R) and p.exists()
 q=dst/p.name
 assert not q.exists()
 if p.is_dir():shutil.copytree(p,q)
 else:shutil.copy2(p,q)
 for s in ([p] if p.is_file() else p.rglob('*')):
  if not s.is_file():continue
  t=q if p.is_file() else q/s.relative_to(p)
  b=s.read_bytes();assert t.read_bytes()==b
  items.append({'source':s.relative_to(R).as_posix(),'destination':t.relative_to(R).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
o={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':role,'tag':tag,'immutable_copy':True,'files':items}
receipt=R/'runtime'/f'DELIVERY_{role}_{tag}.json';assert not receipt.exists()
receipt.write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'role':role,'tag':tag,'files':len(items)}))
