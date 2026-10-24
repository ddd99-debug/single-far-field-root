from pathlib import Path
import json,hashlib,collections
from datetime import datetime,timezone
A=Path('/mnt/g/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
R=Path('/home/ddd/src/Pharos/runtime/ops/pause-upload-20261023T163013Z/restored-paused-20261023t163013z')
U=json.loads((A/'reading/UNIQUE_CONTENT_INITIAL.json').read_text(encoding='utf8'))
facts=[];runs=[];errors=[]
for x in U:
 for lp in x['logical_paths']:
  if '/verifier/runs/'in lp and lp.endswith('/verification.json'):
   b=(R/lp).read_bytes();v=json.loads(b)
   runs.append({'path':lp,'sha256':x['sha256'],'bytes':len(b),'dimension':x['dimension'],'run_id':lp.split('/runs/')[1].split('/')[0],'top_keys':list(v),'verdict':v.get('verdict'),'proof_status':v.get('proof_status'),'json_field_lengths':{k:len(str(z))for k,z in v.items()}})
  if '/fact_graph/facts/'in lp and lp.endswith('.md'):
   text=(R/lp).read_text(encoding='utf8');header=text.split('---',2)[1]if text.startswith('---')else''
   facts.append({'path':lp,'sha256':x['sha256'],'dimension':x['dimension'],'header':header,'reading_status':'UNREAD_UNLESS_SEPARATE_VALID_RECEIPT','verification_status':'NOT_RECONSTRUCTED'})
(A/'reading/HISTORICAL_FACT_LOCATOR.json').write_text(json.dumps(facts,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(A/'reading/HISTORICAL_RUN_LOCATOR.json').write_text(json.dumps(runs,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
unique={}
for r in runs:unique[(r['dimension'],r['run_id'])]=r
print(json.dumps({'fact_paths':len(facts),'run_paths':len(runs),'unique_runs':len(unique),'by_dimension':dict(collections.Counter(r['dimension']for r in unique.values())),'verdicts':dict(collections.Counter(str(r['verdict'])for r in unique.values())),'schema_sample':runs[:2]},ensure_ascii=False))


