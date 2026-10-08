from pathlib import Path
from datetime import datetime, timezone
import json,hashlib
B=Path(__file__).resolve().parents[1]
src=B/'runtime/fetch_task_001.py';dst=B/'runtime/fetch_task_002.py'
assert not dst.exists()
old=src.read_bytes();anchor=b'p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)\n'
assert old.count(anchor)==1
addition=b"op=B/'runtime/operation_input_read_002'\nassert not op.exists()\nop.mkdir(parents=True)\np.OP=op;p.WRITE=False\ncommit_metadata,_=p.api('commits/'+COMMIT)\nassert commit_metadata['sha']==COMMIT\n"
new=old.replace(anchor,anchor+addition)
dst.write_bytes(new);assert src.read_bytes()==old
(B/'runtime/INPUT_FETCH_ERROR_001.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'actual_exit_code':1,'exception':'TypeError: concatenation with uninitialized credential None','tool_chunk_id':'20a40f','network_request_issued':False,'permission_rejection':False,'mathematical_rejection':False,'credential_exported':False,'source001_preserved':True,'correction':'002 initializes existing authenticated read-only helper via fixed commit metadata GET; no configuration change'},indent=2)+'\n',encoding='utf-8',newline='\n')
(B/'runtime/INPUT_FETCH_DERIVATION_002.json').write_text(json.dumps({'source_sha256':hashlib.sha256(old).hexdigest(),'derived_sha256':hashlib.sha256(new).hexdigest(),'original_preserved':True,'existing_lazy_auth_api_reused':True,'permissions_or_configs_changed':False},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'status':'FETCH_002_DERIVED','original_preserved':True}))
