from pathlib import Path
import importlib.util, json, hashlib
from datetime import datetime, timezone
A=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('c136_archive',A/'publication/archive_nonmodel.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.OP=A/'runtime/readonly_prior004'; m.OP.mkdir(exist_ok=False); m.WRITE=False; m.channel()
commit='3de7b9a1c6c6122a311a12768fd0a25bb47a7029'
base='research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/'
rows=[]
for name in ['RESULT.md','DEPENDENCIES.json']:
    path=base+name
    raw=m.api('contents/'+path+'?ref='+commit,raw=True)
    m.public_bytes(raw)
    local='prior_confocal/C020_'+name
    for target in [A/'input'/local,A/'native/generation/data/c136.refs'/local]:
        target.parent.mkdir(parents=True,exist_ok=True)
        assert not target.exists()
        target.write_bytes(raw)
    rows.append({'commit':commit,'path':path,'local':local,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'git_blob_sha1':m.blob(raw)})
binding={'at':datetime.now(timezone.utc).isoformat(),'purpose':'Literal C020 summary scope only; no new carrying theorem imported','files':rows}
raw=(json.dumps(binding,ensure_ascii=False,indent=2)+'\n').encode()
for target in [A/'input/SOURCE_BINDINGS_004.json',A/'native/generation/data/c136.refs/SOURCE_BINDINGS_004.json']: target.write_bytes(raw)
print(json.dumps({'files':len(rows),'status':'EXACT_REMOTE_FETCHED','commit':commit}))
