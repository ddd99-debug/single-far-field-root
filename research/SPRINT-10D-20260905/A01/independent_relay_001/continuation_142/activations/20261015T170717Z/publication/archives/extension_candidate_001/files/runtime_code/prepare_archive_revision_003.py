from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A/'publication'
source=P/'archive_nonmodel_002.py';target=P/'archive_nonmodel_003.py'
assert not target.exists()
s=source.read_text(encoding='utf8')
needle="    if name=='FINAL_AUTHOR_CHECK.json':return True"
replacement="    if name in ('FINAL_AUTHOR_CHECK.json','FREEZE_CHECK.json','LINEAGE.json','NATIVE_CALL_STARTED.json','OWNED_PROCESS_FINISHED.json','NATIVE_TOOL_ERROR.json','EXTENSION_GATE.json'):return True"
assert s.count(needle)==1;s=s.replace(needle,replacement)
s=s.replace("('ARCHIVER_IDENTITY.json','ARCHIVER_IDENTITY_002.json','TASK_RECEIVED.txt')","('ARCHIVER_IDENTITY.json','ARCHIVER_IDENTITY_002.json','ARCHIVER_IDENTITY_003.json','TASK_RECEIVED.txt')")
needle="('hard_stop_watchdog.py','prepare_controller_001.py','native_controller_001.py','native_review_owned.py','prepare_review_001.py','prepare_archive_revision_002.py')"
replacement="('hard_stop_watchdog.py','prepare_controller_001.py','native_controller_001.py','native_review_owned.py','prepare_review_001.py','prepare_archive_revision_002.py','prepare_archive_revision_003.py','bind_native_review_001.py','accept_main_and_gate_extension_001.py','prepare_extension_review_001.py','bind_extension_review_001.py','read_final_native_state_001.py')"
assert s.count(needle)==1;s=s.replace(needle,replacement)
target.write_text(s,encoding='utf8');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
(P/'ARCHIVER_IDENTITY_003.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'original_file':source.name,'original_sha256':sha(source),'new_file':target.name,'new_sha256':sha(target),'changes':'Explicitly include public mathematical lineage/freeze records, actual native call lifecycle and extension gate, plus activation-owned binding and closeout source. No network, protected-branch, exclusion, secret-filter or write-policy changes.','original_preserved':True},indent=2)+'\n',encoding='utf8')
print(json.dumps({'archive_revision':target.name,'sha256':sha(target)}))
