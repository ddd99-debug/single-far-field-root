from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116');H=A/'runtime/publication'
rows=[]
for n in ['runtime/pause_completed_native_stage.py','runtime/finalize_c116_root_archive.py']:
 b=(A/n).read_bytes();rows.append({'path':n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
out=H/'ARCHIVE_ADAPTATION_ADDENDUM002.json';assert not out.exists()
out.write_text(json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'changes':['Actual compact desktop wait and readonly thread metadata returned completed mathematical turn and notLoaded thread, not idle; exact specific completed/error-null turn plus all completed child closes are the lifecycle guard','Current closeout documents/receipts keep literal notLoaded instead of inventing idle; Goal pause-only supported API succeeded'],
'sources':rows,'supported_Goal_pause_executed':True,'new_research_or_model_requests':False,'shared_policy_permissions_or_config_changed':False,'all_previous_adaptation_records_preserved':True,'raw_private_thread_items_archived':False},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'Goal':'paused actual readback','native':'completed; desktop notLoaded','old_goal':'unchanged paused'}))
