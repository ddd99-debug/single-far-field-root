"""Copy existing read-only closeout helpers with stage labels only; do not execute them."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
old=A.parent/'continuation_108/runtime'
rows=[]
for name in ('audit_frozen_boundaries.py','audit_post_archive_frozen_boundaries.py','read_post_archive_native_state.py'):
    src=old/name;dst=A/'runtime'/name
    assert not dst.exists()
    raw=src.read_bytes();new=raw.replace(b'c108',b'c109').replace(b'C108',b'C109').replace(b'T013',b'T014')
    dst.write_bytes(new)
    rows.append({'helper':name,'source_sha256':hashlib.sha256(raw).hexdigest(),'adapted_sha256':hashlib.sha256(new).hexdigest(),'change':'Stage and result-directory labels only. All read-only methods and guards retained.'})
out=A/'runtime/CLOSEOUT_HELPER_ADAPTATION.json';assert not out.exists()
out.write_text(json.dumps({'schema':'c109-closeout-helper-adaptation-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'files':rows,'executed':False,'Goal_config_service_model_Git_mutations':0},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'helpers_prepared':len(rows),'executed':False,'supported_interfaces_unchanged':True}))
