from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A/'publication'
source=P/'archive_nonmodel_001.py';target=P/'archive_nonmodel_002.py'
assert not target.exists()
raw=source.read_text(encoding='utf8')
old="('hard_stop_watchdog.py','prepare_controller_001.py','native_controller_001.py')"
new="('hard_stop_watchdog.py','prepare_controller_001.py','native_controller_001.py','native_review_owned.py','prepare_review_001.py','prepare_archive_revision_002.py')"
assert raw.count(old)==1
target.write_text(raw.replace(old,new),encoding='utf8')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
(P/'ARCHIVER_IDENTITY_002.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'original_file':source.name,'original_sha256':sha(source),'new_file':target.name,'new_sha256':sha(target),'only_change':'Allowlist the activation-local native verification containment and packet preparation source; no network, branch, exclusion or secret-filter changes','original_preserved':True},indent=2)+'\n',encoding='utf8')
(A/'runtime/ENVIRONMENT_STATUS.json').write_text(json.dumps({'at_recorded':datetime.now(timezone.utc).isoformat(),'rh_stack_identity_file':'STACK_IDENTITY.json','lean_version_observed_in_this_activation':'Lean (version 4.29.0-rc8, x86_64-unknown-linux-gnu, commit 513160ea59dfd60defec325636bbc5215a8a6e7e, Release)','mathlib_revision':'UNKNOWN - no C142 Lean project','horizon_version':'0.1.5','horizon_doctor':'completed exit 0; see HORIZON_DOCTOR.txt','horizon_permission_observed':{'allow_launch_tasks':False,'allow_launch_runs':False,'max_parallel':0},'horizon_model_launched':False,'formalization_status':'NOT_FORMALIZED','existing_checkouts_preserved':True,'local_upstream_drift':'Both installed revisions differ from observed upstream HEAD; no update or latest-version claim'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'archive_revision':target.name,'sha256':sha(target)}))
