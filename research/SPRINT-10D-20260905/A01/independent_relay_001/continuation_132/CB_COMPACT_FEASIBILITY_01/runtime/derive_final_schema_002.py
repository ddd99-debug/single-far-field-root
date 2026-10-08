"""Versioned pre-execution binding correction for the actual native FINAL_READY schema.
No mathematical source, existing file, guard, configuration or remote write is changed.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1]
H=B/'runtime/publication'
jobs=[
 (H/'curate_private_stage_001.py',H/'curate_private_stage_002.py',"assert ready['stage']==manifest['native_final_stage']", "assert manifest['native_final_stage']=='CB-COMPACT-FEASIBILITY-01' and ready['problem_id']=='c018_topology/T037' and ready['same_native_goal']==manifest['native_id'] and ready['safe_to_pause'] and ready['all_owned_roles_completed_normally_closed'] and ready['owned_pending_requests']==0"),
 (B/'runtime/prepare_root_archive_001.py',B/'runtime/prepare_root_archive_002.py',"assert ready['stage']=='CB-COMPACT-FEASIBILITY-01'", "assert ready['problem_id']=='c018_topology/T037' and ready['same_native_goal']==N and ready['safe_to_pause'] and ready['all_owned_roles_completed_normally_closed'] and ready['owned_pending_requests']==0")
]
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=[]
for src,dest,old,new in jobs:
 raw=src.read_bytes();text=raw.decode('utf-8');assert text.count(old)==1
 assert not dest.exists();out=text.replace(old,new)
 if dest.name=='prepare_root_archive_002.py':
  old_list="'cb_compact_feasibility_01_contract.py','curate_private_stage_001.py'"
  assert out.count(old_list)==1
  out=out.replace(old_list,"'cb_compact_feasibility_01_contract.py','curate_private_stage_001.py','curate_private_stage_002.py'")
 compile(out,str(dest),'exec');dest.write_text(out,encoding='utf-8',newline='\n')
 rows.append({'source':str(src),'source_sha256':sha(raw),'derived':str(dest),'derived_sha256':sha(dest.read_bytes()),'exact_changed_lookup':old,'actual_supported_binding':new,'existing_source_unchanged':src.read_bytes()==raw,'executed':False})
receipt={'at':datetime.now(timezone.utc).isoformat(),'reason':'Actual FINAL_READY has problem_id and same_native_goal, not a stage field. Correct before either preparation/curation adapter is executed; no false native field added.','guard_relaxation':False,'native_source_changed':False,'rows':rows}
f=B/'runtime/FINAL_SCHEMA_DERIVATION_002.json';assert not f.exists();f.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'status':'VERSIONED_SCHEMA_BINDING_DERIVED_SYNTAX_CHECKED_NOT_EXECUTED','files':len(rows)}))
