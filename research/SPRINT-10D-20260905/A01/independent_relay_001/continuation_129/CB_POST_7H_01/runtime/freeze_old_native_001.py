from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,re
B=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_129/CB_POST_7H_01')
N=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T033')
sha=lambda x:hashlib.sha256(x).hexdigest()
ready_raw=(N/'FINAL_READY.json').read_bytes()
assert sha(ready_raw)=='97fcb0f689dd4c053fa13ea8352dd58fe9975e3656a46f3d607dd8be1d7ea98e'
rows=[]
for line in (N/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
 if not line.strip():continue
 m=re.fullmatch(r'([0-9a-f]{64})  (.+)',line);assert m,line
 digest,name=m.groups();f=(N/name).resolve()
 assert f.is_relative_to(N.resolve()) and f.is_file()
 raw=f.read_bytes();assert sha(raw)==digest,name
 rows.append({'path':name,'bytes':len(raw),'sha256':digest})
rec={'observed_utc':datetime.now(timezone.utc).isoformat(),'baseline_commit':'b745d6a2764287594f39b27269f88a81f9a5359c','protected_native_root':str(N),'FINAL_READY_sha256':sha(ready_raw),'CHECKSUMS_sha256':sha((N/'CHECKSUMS.sha256').read_bytes()),'all_declared_native_files_match':True,'files':rows,'scope':'Exact old T033 final native checksum corpus only; not a semantic proof read or entire-repository freeze.'}
f=B/'runtime/PROTECTED_BASELINE_FILES.json';assert not f.exists()
f.write_text(json.dumps(rec,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'observed_utc':rec['observed_utc'],'protected_native_files':len(rows),'all_match':True,'old_READY_exact':True}))

