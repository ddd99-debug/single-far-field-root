from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
A=Path(__file__).resolve().parents[1];P=A/'publication'
source=P/'archive_nonmodel_003.py';target=P/'archive_nonmodel_004.py'
assert not target.exists()
s=source.read_text(encoding='utf8')
needle="    if name in ('FINAL_AUTHOR_CHECK.json','FREEZE_CHECK.json','LINEAGE.json','NATIVE_CALL_STARTED.json','OWNED_PROCESS_FINISHED.json','NATIVE_TOOL_ERROR.json','EXTENSION_GATE.json'):return True"
replacement="    if name in ('FINAL_AUTHOR_CHECK.json','FREEZE_CHECK.json','LINEAGE.json','NATIVE_CALL_STARTED.json','OWNED_PROCESS_FINISHED.json','NATIVE_TOOL_ERROR.json','EXTENSION_GATE.json','SUPPLEMENTAL_PROVISION.json','EFFECTIVE_INPUT_REFS.json','DELIVERY_CHECKSUMS.sha256'):return True"
assert s.count(needle)==1;s=s.replace(needle,replacement)
needle="'ARCHIVER_IDENTITY_003.json','TASK_RECEIVED.txt'"
assert s.count(needle)==1;s=s.replace(needle,"'ARCHIVER_IDENTITY_003.json','ARCHIVER_IDENTITY_004.json','TASK_RECEIVED.txt'")
needle="'OLD_GOAL_AFTER_METADATA.json','CURRENT_THREAD_FINAL_METADATA.json','OLD_THREAD_METADATA.json'"
assert s.count(needle)==1;s=s.replace(needle,"'OLD_GOAL_AFTER_METADATA.json','CURRENT_THREAD_FINAL_METADATA.json','READONLY_FINAL_BINDING.json','OLD_THREAD_METADATA.json'")
needle="'bind_extension_review_001.py','read_final_native_state_001.py')"
assert s.count(needle)==1;s=s.replace(needle,"'bind_extension_review_001.py','read_final_native_state_001.py','finalize_math_001.py','prepare_archive_revision_004.py')")
target.write_text(s,encoding='utf8');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
(P/'ARCHIVER_IDENTITY_004.json').write_text(json.dumps({
 'at':datetime.now(timezone.utc).isoformat(),'original_file':source.name,'original_sha256':sha(source),
 'new_file':target.name,'new_sha256':sha(target),'original_preserved':True,
 'changes':'Explicitly include the four previously omitted safe supplemental provision/input/checksum files, final read-only native binding, and exact documentation scripts. No mathematics, request, network, protected-branch, exclusion, secret-filter or write-policy changes.',
 'permission_or_config_changes':False,'private_transcripts_included':False},indent=2)+'\n',encoding='utf8')
print(json.dumps({'archive_revision':target.name,'sha256':sha(target)}))
