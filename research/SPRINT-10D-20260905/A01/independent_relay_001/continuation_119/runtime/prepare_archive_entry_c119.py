"""Labels-only preparation of existing guarded private archive entries; no publication."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];OLD=A.parent/'continuation_118'
sha=lambda b:hashlib.sha256(b).hexdigest();rows=[]
for rel in ('runtime/check_preservation.py','runtime/publication/publish_stage.py','runtime/publication/c118_contract.py','runtime/publication/curate_stage.py'):
    src=OLD/rel;raw=src.read_bytes();s=raw.decode('utf-8')
    if rel.endswith('publish_stage.py'):
        tail="<!-- A01-C117-T -->\\nC117: #89; CB/SC UNRESOLVED."
        assert tail in s;s=s.replace(tail,'__C119_PREDECESSOR_POINTER__')
    s=s.replace('C118','C119').replace('c118','c119').replace('continuation_118','continuation_119').replace('T023','T024')
    s=s.replace('dd1c01d1ab9afba4d86927998f8b404a08c9c816','52d0461bb7dff49fc4d004d37ed95f0467fb75ca')
    if rel.endswith('publish_stage.py'):
        s=s.replace('__C119_PREDECESSOR_POINTER__',"<!-- A01-C118-T -->\\nC118: #89; CB/SC UNRESOLVED.")
        s=s.replace('stage118.index','stage119.index').replace('Archive C119 complete vector response and protected-step research','Archive C119 actual field transport and full strong-response research')
    dst=A/rel.replace('c118_contract.py','c119_contract.py');assert not dst.exists(),str(dst)
    dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(s,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':sha(raw),'destination':dst.relative_to(A).as_posix(),'sha256':sha(dst.read_bytes()),'adaptation':'Current C119/T024/baseline/compact predecessor pointer only. Same API/privacy/byte/tree/index/cumulative-policy/actual-pause/readback checks.'})
out=A/'runtime/publication/ARCHIVE_ENTRY_ADAPTATION_C119.json';assert not out.exists()
out.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'rows':rows,'old_sources_changed':False,'archive_prepared_or_published':False,'Goal_remote_original_index_mutations':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'guarded_entries_adapted':len(rows),'publication_executed':False}))
