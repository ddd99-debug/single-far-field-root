"""Drop the rejected unnecessary commit metadata request; retain unchanged guard."""
from pathlib import Path
from datetime import datetime, timezone
import json,hashlib
B=Path(__file__).resolve().parents[1]
src=B/'runtime/fetch_task_002.py';dst=B/'runtime/fetch_task_003.py'
assert not dst.exists()
old=src.read_bytes()
changes=[
 (b"op=B/'runtime/operation_input_read_002'", b"op=B/'runtime/operation_input_read_003'"),
 (b"commit_metadata,_=p.api('commits/'+COMMIT)\nassert commit_metadata['sha']==COMMIT", b"pr_metadata,_=p.api('pulls/91')\np.check_pr(pr_metadata,'609bc2a1521f1570cff4396a03b8b1db42061381')\nassert pr_metadata['head']['repo']['private'] is True")
]
new=old
for before,after in changes:
 assert new.count(before)==1
 new=new.replace(before,after)
dst.write_bytes(new);assert src.read_bytes()==old
(B/'runtime/INPUT_FETCH_GUARD_REJECTION_002.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'actual_exit_code':1,'tool_chunk_id':'28b6c8','action':'unnecessary commits metadata GET through old locked publication helper','actual_guard_return':'API endpoint outside locked read scope','network_request_issued':False,'rejected_endpoint_retried':False,'guard_or_permissions_changed':False,'mathematical_rejection':False,'alternative':'existing allowed pulls/91 live binding initializes the existing read-only credential; explicitly user-authorized immutable TASK/MANIFEST raw-file read is retained'},indent=2)+'\n',encoding='utf-8',newline='\n')
(B/'runtime/INPUT_FETCH_DERIVATION_003.json').write_text(json.dumps({'source_sha256':hashlib.sha256(old).hexdigest(),'derived_sha256':hashlib.sha256(new).hexdigest(),'original_preserved':True,'rejected_metadata_request_removed':True,'locked_helper_unchanged':True,'old_task_or_goal_bytes_modified':False},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'status':'FETCH_003_DERIVED','rejected_endpoint_not_retried':True,'guards_unchanged':True}))
