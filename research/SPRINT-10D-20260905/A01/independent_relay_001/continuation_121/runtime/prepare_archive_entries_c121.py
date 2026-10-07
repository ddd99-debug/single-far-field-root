"""Current-label reuse of existing private additive archive entries, no publication."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
A=Path(__file__).resolve().parents[1];OLD=A.parent/'continuation_120';H=A/'runtime/publication'
sha=lambda b:hashlib.sha256(b).hexdigest();rows=[]
specs=[('runtime/publication_corrected_002/publish_stage.py','publish_stage.py'),('runtime/publication_corrected_002/c120_contract.py','c121_contract.py'),('runtime/publication/curate_stage.py','curate_stage.py')]
for src_rel,dst_name in specs:
    src=OLD/src_rel;raw=src.read_bytes();s=raw.decode('utf-8')
    if dst_name=='publish_stage.py':
        before="<!-- A01-C119-T -->\\nC119: #89; CB/SC UNRESOLVED."
        assert s.count(before)==1;s=s.replace(before,'__C121_PREDECESSOR_POINTER__')
    s=s.replace('C120','C121').replace('c120','c121').replace('continuation_120','continuation_121').replace('T025','T026')
    s=s.replace('841dce2218deab3d83c0e605de682776b49066a4','185919ed65a9bdb18bc7a0320cd3ee3e62a50ed3')
    if dst_name=='publish_stage.py':
        s=s.replace('__C121_PREDECESSOR_POINTER__',"<!-- A01-C120-T -->\\nC120: #89; CB/SC UNRESOLVED.")
        s=s.replace('stage120.index','stage121.index')
        s=s.replace('Archive C121 fixed-plane static matching and scoped prolate obstruction research','Archive C121 phase-resolved complete second-wall research')
    if dst_name=='curate_stage.py':
        needle="    else:included.append(copy(src,A/'topology_T026'/rel))"
        assert s.count(needle)==1
        s=s.replace(needle,"""    else:
        dest=A/'topology_T026'/rel
        if src.suffix.lower()=='.json':
            try:json.loads(b)
            except (ValueError,UnicodeDecodeError):
                assert len(b)==0 or src.name.lower().endswith(('stdout.json','stderr.json')),str(src)
                dest=dest.with_name(dest.name+'.txt')
        included.append(copy(src,dest))""")
    dst=H/dst_name;assert not dst.exists(),str(dst);dst.write_text(s,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':sha(raw),'destination':dst_name,'sha256':sha(dst.read_bytes()),'change':'Current labels/baseline/compact predecessor pointer; existing private/tree/exclusion/index/policy/pause guards retained. Curation adds byte-exact .txt alias only for empty or designated non-JSON stdout/stderr, originals unchanged.'})
f=H/'ARCHIVE_ENTRY_ADAPTATION_C121.json';assert not f.exists();f.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'rows':rows,'archive_prepared_or_published':False,'old_sources_changed':False,'Goal_remote_original_index_mutations':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'entries_adapted':len(rows),'publication_executed':False}))
