"""Verify immutable task binding and derive existing read-only start observation."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1]
R=B.parents[1];old=R/'continuation_131/CB_EXACT_MECHANISM_01'
I=B/'input';raw=(I/'TASK.md').read_bytes();manifest=json.loads((I/'MANIFEST.json').read_bytes())
assert manifest['logical_stage']=='CB-COMPACT-FEASIBILITY-01'
assert manifest['mathematical_baseline']=='4c91b836ce3a5308da2066da9ff28c4045c95fd3'
assert not manifest['execution_started_by_web'] and manifest['quota_burn_target'] is None
assert len(manifest['files'])==1
r=manifest['files'][0]
sha=lambda x:hashlib.sha256(x).hexdigest()
blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert r['path']=='TASK.md' and r['bytes']==len(raw)==11808
assert r['sha256']==sha(raw)=='683ecf136846acb862c0332fd5d271cffc6b7a2b8e709e57537086622edde04a'
assert r['git_blob_sha1']==blob=='10f8f541a8cd6e5951e84b10a94d1d9cb9d161eb'
assert sha((I/'MANIFEST.json').read_bytes())=='bc94e0f0a64102e64ac63a8e78cd30f52d7180a6c7e816c289700eaeba362034'
assert not (I/'VERIFIED_INPUT_BINDING.json').exists()
(I/'VERIFIED_INPUT_BINDING.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'task_commit':'c278c986df24c757239f2679a9c84283c96a594b','mathematical_baseline':manifest['mathematical_baseline'],'task_bytes':len(raw),'task_sha256':sha(raw),'task_git_blob_sha1':blob,'manifest_sha256':sha((I/'MANIFEST.json').read_bytes()),'full_root_read':True,'all_manifest_checks_passed':True,'raw_bytes_normalized':False,'checkout_reset_or_merge':False},indent=2)+'\n',encoding='utf-8',newline='\n')
objective=(old/'CURRENT_GOAL_OBJECTIVE.md').read_bytes()
assert not (B/'CURRENT_GOAL_OBJECTIVE.md').exists()
(B/'CURRENT_GOAL_OBJECTIVE.md').write_bytes(objective)
src=old/'runtime/start_goal_read_001.py';dst=B/'runtime/start_goal_read_001.py'
assert not dst.exists();previous=src.read_bytes()
changes=[
 (b'continuation_130/CB_PHASE_CERT_01',b'continuation_131/CB_EXACT_MECHANISM_01',2),
 (b'01a11a12-42b6-7b93-b208-784587171330',b'01a11b2c-b42d-7002-990d-e8f3fb00508e',1),
 (b'cb_exact_mechanism01_start_goal_read',b'cb_compact_feasibility01_start_goal_read',1)
]
new=previous
for before,after,count in changes:
 assert new.count(before)==count,(before,new.count(before))
 new=new.replace(before,after)
dst.write_bytes(new);assert src.read_bytes()==previous
(B/'runtime/START_READONLY_ADAPTER_DERIVATION_001.json').write_text(json.dumps({'source':str(src),'source_sha256':sha(previous),'derived_sha256':sha(new),'changes':['prior immutable archive/completed turn binding','read-only client name'],'original_unchanged':True,'Goal_or_thread_start_or_model_request':False,'RPC_allowlist_unchanged':True},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'status':'IMMUTABLE_INPUT_VERIFIED_START_ADAPTER_READY','bytes':len(raw),'sha256':sha(raw),'goal_objective_copied_exact':True}))
