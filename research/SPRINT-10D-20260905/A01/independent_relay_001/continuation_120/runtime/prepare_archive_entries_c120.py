"""Adapt current stage labels in the established private archive guard entries.
No Git/remote/Goal mutation, service/request action, or change to old sources.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];OLD=A.parent/'continuation_119'
sha=lambda b:hashlib.sha256(b).hexdigest();rows=[]
for rel in ('runtime/publication/publish_stage.py','runtime/publication/c119_contract.py','runtime/publication/curate_stage.py'):
    src=OLD/rel;raw=src.read_bytes();text=raw.decode('utf-8')
    if rel.endswith('publish_stage.py'):
        predecessor="<!-- A01-C118-T -->\\nC118: #89; CB/SC UNRESOLVED."
        assert text.count(predecessor)==1
        text=text.replace(predecessor,'__C120_PREDECESSOR_POINTER__')
    text=text.replace('C119','C120').replace('c119','c120').replace('continuation_119','continuation_120').replace('T024','T025')
    text=text.replace('52d0461bb7dff49fc4d004d37ed95f0467fb75ca','841dce2218deab3d83c0e605de682776b49066a4')
    if rel.endswith('publish_stage.py'):
        text=text.replace('__C120_PREDECESSOR_POINTER__',"<!-- A01-C119-T -->\\nC119: #89; CB/SC UNRESOLVED.")
        text=text.replace('stage119.index','stage120.index')
        text=text.replace('Archive C120 actual field transport and full strong-response research','Archive C120 fixed-plane static matching and scoped prolate obstruction research')
    dest=A/rel.replace('c119_contract.py','c120_contract.py');assert not dest.exists(),str(dest)
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(text,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':sha(raw),'destination':dest.relative_to(A).as_posix(),'sha256':sha(dest.read_bytes()),'adaptation':'C120/T025/current baseline/compact predecessor pointer only. Same private/API/tree/byte/index/cumulative-policy/actual-pause/readback guards. No preassigned mathematical verdict.'})
out=A/'runtime/publication/ARCHIVE_ENTRY_ADAPTATION_C120.json';assert not out.exists()
out.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'rows':rows,'old_sources_changed':False,'archive_prepared_or_published':False,'Goal_remote_original_index_mutations':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'guarded_entries_adapted':len(rows),'publication_executed':False,'guards_changed':False}))
