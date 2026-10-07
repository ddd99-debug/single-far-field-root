"""Current labels only adaptation of existing guarded private archive helpers."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];OLD=A.parent/'continuation_117'
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=[]
for rel in ('runtime/check_preservation.py','runtime/publication/publish_stage.py','runtime/publication/c117_contract.py','runtime/publication/curate_stage.py'):
    src=OLD/rel;raw=src.read_bytes();s=raw.decode('utf-8')
    if rel.endswith('publish_stage.py'):
        tail="<!-- A01-C116-T -->\\nC116: #89; CB/SC UNRESOLVED."
        assert tail in s;s=s.replace(tail,'__C118_PREDECESSOR_POINTER__')
    s=s.replace('C117','C118').replace('c117','c118').replace('continuation_117','continuation_118').replace('T022','T023')
    s=s.replace('2958c1110f73ee3bc1afc0edc7f8f4a035d5c5b6','dd1c01d1ab9afba4d86927998f8b404a08c9c816')
    if rel.endswith('publish_stage.py'):
        s=s.replace('__C118_PREDECESSOR_POINTER__',"<!-- A01-C117-T -->\\nC117: #89; CB/SC UNRESOLVED.")
        s=s.replace('stage117.index','stage118.index')
        s=s.replace('Archive C118 free-control response and normalized-family research','Archive C118 complete vector response and protected-step research')
    dst=A/rel.replace('c117_contract.py','c118_contract.py');assert not dst.exists(),str(dst)
    dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(s,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':sha(raw),'destination':dst.relative_to(A).as_posix(),'sha256':sha(dst.read_bytes()),'adaptation':'Current stage/baseline/T023/previous compact pointer/commit label only; API, privacy/byte/tree/index/cumulative-policy/actual-pause checks and readback guards retained'})
f=A/'runtime/publication/ARCHIVE_ENTRY_ADAPTATION_C118.json';assert not f.exists()
f.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'rows':rows,'old_sources_changed':False,'runtime_entries_executed':False,'Goal_or_remote_or_original_index_mutations':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'adapted':len(rows),'publication_executed':False,'Goal_changes':0}))
