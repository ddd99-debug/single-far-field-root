from pathlib import Path
from collections import Counter
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
a=Path(r'G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
u=json.loads((a/'reading/UNIQUE_CONTENT_INITIAL.json').read_text(encoding='utf8'))
stats={}
for x in u:
 e=x['ext'];s=stats.setdefault(e,[0,0]);s[0]+=1;s[1]+=x['bytes']
print(json.dumps(sorted(stats.items(),key=lambda p:-p[1][1])[:40],ensure_ascii=False))
for x in u:
 p=x['representative']
 if any(z in p for z in ['ALL_PHAROS_PAUSED','20261023T160410Z','PROGRESS_20261023.md','ac6edaca56e3ddfa','a29d2dae13ff679c']) or p.endswith('/fact_registry.json'):
  print(json.dumps({k:v for k,v in x.items() if k!='logical_paths'},ensure_ascii=False))

