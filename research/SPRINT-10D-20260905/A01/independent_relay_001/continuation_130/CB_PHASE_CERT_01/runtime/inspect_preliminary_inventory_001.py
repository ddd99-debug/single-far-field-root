from pathlib import Path
import json,hashlib,re
from collections import Counter
P=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T035')
B=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01')
rows=[];groups=Counter();large=[];forbidden=[]
pattern=re.compile(rb'"(?:account_id|chatgpt_account_id|access_token|refresh_token|api_key|authorization|reasoning_content|chain_of_thought|model_reasoning)"\\s*:',re.I)
for f in P.rglob('*'):
    if not f.is_file():continue
    raw=f.read_bytes();name=f.relative_to(P).as_posix();dg=hashlib.sha256(raw).hexdigest()
    groups[dg]+=1
    rows.append({'path':name,'bytes':len(raw),'sha256':dg})
    if len(raw)>1000000:large.append({'path':name,'bytes':len(raw)})
    if pattern.search(raw):forbidden.append(name)
out={'status':'PRELIMINARY_NOT_FROZEN','files':len(rows),'bytes':sum(r['bytes'] for r in rows),'distinct_byte_objects':len(groups),'by_category':dict(Counter(r['path'].split('/')[0] for r in rows)),'oversized':large,'privacy_guard_trigger_paths':forbidden,'file_rows':rows}
f=B/'runtime/PRELIMINARY_NATIVE_INVENTORY_001.json'
assert not f.exists()
f.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:v for k,v in out.items() if k!='file_rows'}))
