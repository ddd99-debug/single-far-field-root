from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path('/mnt/g/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
R=Path('/home/ddd/src/Pharos/runtime/ops/pause-upload-20261023T163013Z/restored-paused-20261023t163013z')
for role in ['reader_A','reader_B']:
 W=A/'native'/role;Q=json.loads((W/'input/QUEUE.json').read_text())
 dest=W/'input/public_corpus';dest.mkdir(exist_ok=False)
 evidence=[]
 for i,x in enumerate(Q):
  b=(R/x['representative']).read_bytes();assert len(b)==x['bytes']and hashlib.sha256(b).hexdigest()==x['sha256']
  p=dest/(x['sha256']+x['ext']);p.write_bytes(b)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256']
  evidence.append({'sha256':x['sha256'],'bytes':len(b),'relative_path':p.relative_to(W).as_posix(),'logical_path':x['representative']})
  if (i+1)%3000==0:print(json.dumps({'role':role,'staged':i+1}),flush=True)
 (W/'input/STAGED_INPUT_BINDING.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'source_commit':'4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f','read_only_source':True,'permissions_modified':False,'unchanged_public_inputs':evidence},ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'role':role,'staged':len(Q),'done':True}),flush=True)

