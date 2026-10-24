from pathlib import Path
from datetime import datetime,timezone
import json,sys,hashlib
sys.stdout.reconfigure(encoding='utf8')
A=Path(__file__).resolve().parents[1]
old=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
R=Path(r'\\wsl.localhost\Ubuntu-24.04\home\ddd\src\Pharos\runtime\ops\pause-upload-20261023T163013Z\restored-paused-20261023t163013z')
U=json.loads((old/'reading/UNIQUE_CONTENT_INITIAL.json').read_text(encoding='utf8'))
x=next(x for x in U if x['sha256']==sys.argv[1]); b=(R/x['representative']).read_bytes()
assert hashlib.sha256(b).hexdigest()==x['sha256']
dest=A/'sources'/('history_'+x['sha256']+x['ext'])
if not dest.exists():dest.write_bytes(b)
lines=b.decode('utf8').splitlines(keepends=True);s=int(sys.argv[2]);e=min(s+int(sys.argv[3])-1,len(lines))
meta={'at':datetime.now(timezone.utc).isoformat(),'source_commit':'4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f','sha256':x['sha256'],'logical_path':x['representative'],'bytes':len(b),'start_line':s,'end_line':e,'total_lines':len(lines),'eof':e==len(lines),'reader':'W3_root','delivery_only':True,'aliases':len(x['logical_paths'])}
with(A/'reading/ROOT_HISTORY_DELIVERY.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(meta,ensure_ascii=False)+'\n')
print(json.dumps(meta,ensure_ascii=False))
for i,l in enumerate(lines[s-1:e],s):print(str(i)+': '+l,end='' if l.endswith('\n') else '\n')
print('\nEND_OF_DELIVERY')
