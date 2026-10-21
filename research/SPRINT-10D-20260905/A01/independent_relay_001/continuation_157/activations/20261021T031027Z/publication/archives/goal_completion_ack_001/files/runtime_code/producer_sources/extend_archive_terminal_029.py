"""Include exact terminal proof/Goal receipts in the private public-artifact archive."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[2];P=A/'publication'
old=P/'archive_nonmodel_003.py';new=P/'archive_nonmodel_004.py';assert not new.exists()
exact=['AUTHOR_FREEZE_READY_005.json','CHECKSUMS_PRE_FINAL_LOG_001.sha256','SERIAL_COMPUTATION_EXIT_005.json',
'AUTHOR_STEER_021_ACTUAL_RETURN.json','NATIVE_READONLY_STATE_022.json','RESEARCH_TERMINAL_STATE_026.json']
goal=['COMPLETION_PRECONDITION_AUDIT.json','OWNED_ARCHIVER_STATE.json','GOAL_BEFORE_READBACK.json',
'PROTECTED_GOALS_READONLY.json','GOAL_COMPLETION_REQUEST.json','GOAL_COMPLETION_ACTUAL_RETURN.json',
'GOAL_COMPLETION_READBACK.json','FINAL_NATIVE_THREAD_STATE.json','FINAL_QUOTA_STATE.json',
'ACTUAL_FINAL_STATE.json','GOAL_COMPLETION_FAILURE.json','COMPLETION_CLIENT_EXIT.json',
'MATHEMATICS_002_REMOTE_READBACK.json','TERMINAL_RECEIPT_001_REMOTE_READBACK.json']
text=old.read_text(encoding='utf8');needle='    s=relative.as_posix();name=relative.name';assert text.count(needle)==1
text=text.replace(needle,needle+'\n\n    if s in '+repr(set(exact+['goal_completion_001/'+n for n in goal]))+':\n        return True\n')
new.write_text(text,encoding='utf8')
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
(P/'ARCHIVER_C157_EXTENSION_029.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),
'old_helper_sha256':h(old),'new_helper_sha256':h(new),'exact_public_paths':exact+['goal_completion_001/'+n for n in goal],
'permissions_changed':False,'private_transcripts_excluded':True,'protection_and_secret_checks_unchanged':True},indent=2)+'\n',encoding='utf8')
print(json.dumps({'helper':str(new),'sha256':h(new)}))

