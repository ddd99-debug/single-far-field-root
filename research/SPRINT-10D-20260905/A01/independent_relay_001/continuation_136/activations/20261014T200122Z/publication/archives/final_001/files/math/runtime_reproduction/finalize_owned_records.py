from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c136';C=A/'runtime/controller'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def put(name,obj): (M/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
stop=json.loads((C/'STOP_EVIDENCE.json').read_bytes())
end=json.loads((C/'MAIN_LAST_RETURN.json').read_bytes())
process=json.loads((C/'PROCESS_EXIT.json').read_bytes())
old=json.loads((C/'OLD_GOAL_AFTER_METADATA.json').read_bytes())
current=json.loads((C/'CURRENT_THREAD_FINAL_METADATA.json').read_bytes())
assert end['turn']['status']=='completed' and process['exit_code']==0 and stop['known_turn_id'] is None
assert old['status']=='paused' and current['goal_present'] is False
ready=json.loads((M/'REVIEW_READY.json').read_bytes())
for row in ready['files']:
    raw=(M/Path(row['path']).name).read_bytes()
    assert sha(raw)==row['sha256'] and len(raw)==row['bytes']
index=json.loads((M/'RESULTS_INDEX.json').read_bytes())
for row in index['files']:
    rel=Path(row['path']).relative_to('results/c136')
    raw=(M/rel).read_bytes()
    assert sha(raw)==row['sha256'] and len(raw)==row['bytes'],str(rel)
put('ROOT_FINAL_SOURCE_BINDING.json',{'at':now(),'frozen_packet_files_unchanged':True,'author_index_rows_checked':len(index['files']),'author_index_rows_all_equal':True,'new_files_after_author_index':'Root closeout/runtime inventory and final readback are indexed separately by ROOT_RESULTS_INDEX and archive MANIFEST.'})
put('ROLE_REGISTRY_002.json',{'at':now(),'supersedes_current_state_only':'ROLE_REGISTRY_001.json','C136_native_author_thread':current['id'],'author_turn':end['turn'],'author_return_utc':end['at'],'owned_controller_exit':process,'self_verifier_inflight':0,'native_verifier_001':'actual correct returned and bound; no later request','C136_current_app_status':current['status'],'C136_goal_present':False,'old_goal_status_read_only':old['status'],'old_goal_mutated':False,'scheduled_role_overlap_peak':3,'provider_backend_identity':'UNKNOWN','provider_internal_outstanding':'UNKNOWN','pharos_started':False,'horizon_launched':False,'no_C137':True})
sources=[A/'runtime'/n for n in ['native_controller_001.py','verify_packet_001.py','bind_verifier_001.py','bind_verifier_return_001.py','fetch_prior004.py','read_final_states.py','make_final_inventory.py','finalize_owned_records.py']]+[A/'publication/archive_nonmodel.py',A/'publication/archive_nonmodel_v002.py']
dest=M/'runtime_reproduction';dest.mkdir(exist_ok=False)
rows=[]
for p in sources:
    raw=p.read_bytes();(dest/p.name).write_bytes(raw)
    rows.append({'source':str(p),'copy':'runtime_reproduction/'+p.name,'bytes':len(raw),'sha256':sha(raw)})
put('RUNTIME_SOURCE_BINDING.json',{'at':now(),'files':rows,'credentials_or_private_transcripts_included':False,'existing_authenticated_channel_dependency':'The archiver uses the already authorized local channel; C064 artifacts and credentials are not copied or pushed.'})
print(json.dumps({'author_index_rows_checked':len(index['files']),'frozen_packet_unchanged':True,'owned_controller_exit':process['exit_code'],'old_goal':old['status'],'new_goal_present':False}))
