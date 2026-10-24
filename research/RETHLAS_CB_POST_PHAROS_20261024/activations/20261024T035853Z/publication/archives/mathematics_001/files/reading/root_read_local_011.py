from pathlib import Path
from datetime import datetime,timezone
import json,sys,hashlib
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parents[1];R=Path(r'\\wsl.localhost\Ubuntu-24.04\home\ddd\src\Pharos\runtime\ops\pause-upload-20261023T163013Z\restored-paused-20261023t163013z')
U=json.loads((A/'reading/UNIQUE_CONTENT_INITIAL.json').read_text(encoding='utf8'));Q={x['sha256']:x for x in U}
x=Q[sys.argv[1]];p=next((A/'native'/r/'input/public_corpus'/(x['sha256']+x['ext'])for r in ['reader_A','reader_B']if(A/'native'/r/'input/public_corpus'/(x['sha256']+x['ext'])).exists()),R/x['representative']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==x['sha256'];text=b.decode('utf8');lines=text.splitlines(keepends=True)
s=int(sys.argv[2])if len(sys.argv)>2 else 1

n=int(sys.argv[3])if len(sys.argv)>3 else 180;e=min(s+n-1,len(lines))
meta={'at':datetime.now(timezone.utc).isoformat(),'sha256':x['sha256'],'path':x['representative'],'bytes':len(b),'start_line':s,'end_line':e,'lines':len(lines),'eof':e==len(lines),'reader':'coordinator','delivery_only':True}
with(A/'reading/ROOT_DELIVERY_INTERVALS.jsonl').open('a',encoding='utf8')as f:f.write(json.dumps(meta,ensure_ascii=False)+'\n')
print(json.dumps(meta,ensure_ascii=False))
for i,l in enumerate(lines[s-1:e],s):print(str(i)+': '+l,end=''if l.endswith('\n')else'\n')
print('\nEND_OF_DELIVERY')

