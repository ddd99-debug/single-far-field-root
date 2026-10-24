from pathlib import Path
from collections import Counter
import json
A=Path('/mnt/g/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
R=Path('/home/ddd/src/Pharos/runtime/ops/pause-upload-20261023T163013Z/restored-paused-20261023t163013z')
u=json.loads((A/'reading/UNIQUE_CONTENT_INITIAL.json').read_text())
for x in sorted([x for x in u if x['ext']=='.log'],key=lambda x:-x['bytes'])[:4]:
 stats=Counter();examples=[];p=R/x['representative']
 with p.open('r',encoding='utf8',errors='replace')as f:
  for i,l in enumerate(f):
   if i>=120:break
   try:v=json.loads(l)
   except Exception:
    stats['non_json']+=1
    if len(examples)<5:examples.append({'line':i+1,'type':'non_json','length':len(l),'prefix_class':'timestamp'if l.startswith('[')else'other'})
    continue
   typ=v.get('type',v.get('method','UNKNOWN'));it=v.get('item',{})
   stats[str(typ)+':'+str(it.get('type',''))]+=1
   if len(examples)<5:examples.append({'line':i+1,'type':typ,'keys':list(v),'item_keys':list(it)if isinstance(it,dict)else None})
 print(json.dumps({'path':x['representative'],'sampled_lines':i,'types':dict(stats),'schema_only':examples}))

