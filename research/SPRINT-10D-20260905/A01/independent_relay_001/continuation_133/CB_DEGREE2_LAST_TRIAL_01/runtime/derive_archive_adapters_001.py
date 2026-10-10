"""Retarget existing same-Goal / single-private-writer adapters without guard changes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1];R=B.parents[1];OLD=R/'continuation_132/CB_COMPACT_FEASIBILITY_01'
H=B/'runtime/publication';H.mkdir(parents=True,exist_ok=True)
changes=[
(b'4c91b836ce3a5308da2066da9ff28c4045c95fd3',b'9d314eaa2a617f41d75278fb2b4f30fbf5445e2f'),
(b'continuation_132/CB_COMPACT_FEASIBILITY_01',b'continuation_133/CB_DEGREE2_LAST_TRIAL_01'),
(b'CB-COMPACT-FEASIBILITY-01',b'CB-DEGREE2-LAST-TRIAL-01'),
(b'cb-compact-feasibility-01',b'cb-degree2-last-trial-01'),
(b'cb_compact_feasibility_01_contract',b'cb_degree2_last_trial_01_contract'),
(b'c018_topology/T037',b'c018_topology/T038'),(b'topology_T037',b'topology_T038'),
(b'01a11bc0-0df8-7743-8bbd-7644648ac953',b'01a125e2-8336-7ae1-acfb-3c50a1671a35'),
(b'cb_compact_feasibility01_supported_goal_close',b'cb_degree2_last_trial01_supported_goal_close'),
(b'cb_compact_feasibility01_post_archive_readonly',b'cb_degree2_last_trial01_post_archive_readonly'),
(b'archive/a01-cb-degree2-last-trial-01-20261008',b'archive/a01-cb-degree2-last-trial-01-20261010')]
pairs=[('runtime/publication/cb_compact_feasibility_01_contract.py','runtime/publication/cb_degree2_last_trial_01_contract.py'),('runtime/publication/curate_private_stage_002.py','runtime/publication/curate_private_stage_001.py'),('runtime/publication/read_snapshot.py','runtime/publication/read_snapshot.py'),('runtime/publication/publish_private_ref.py','runtime/publication/publish_private_ref.py'),('runtime/publication/review_exact_whitespace.py','runtime/publication/review_exact_whitespace.py'),('runtime/pause_same_goal_001.py','runtime/pause_same_goal_001.py'),('runtime/publication/post_archive_goal_readback_001.py','runtime/publication/post_archive_goal_readback_001.py')]
rows=[]
for src,dst in pairs:
 raw=(OLD/src).read_bytes();new=raw;applied=[]
 for before,after in changes:
  if before in new:
   applied.append({'from':before.decode(),'to':after.decode(),'occurrences':new.count(before)});new=new.replace(before,after)
 if src.endswith('read_snapshot.py'):
  before=b'refs/heads/archive/a01-cb-exact-mechanism-01-20261008';after=b'refs/heads/archive/a01-cb-compact-feasibility-01-20261008'
  assert new.count(before)==1;new=new.replace(before,after);applied.append({'from':before.decode(),'to':after.decode(),'occurrences':1})
 if src.endswith('publish_private_ref.py'):
  before=b'bounded full-plane finite-matching feasibility research';after=b'one fixed-family final degree-two trial and route decision'
  assert new.count(before)==1;new=new.replace(before,after);applied.append({'from':before.decode(),'to':after.decode(),'occurrences':1})
 f=B/dst;assert not f.exists();f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(new);compile(new.decode('utf-8'),str(f),'exec')
 assert (OLD/src).read_bytes()==raw
 rows.append({'source':str(OLD/src),'source_sha256':hashlib.sha256(raw).hexdigest(),'derived':dst,'derived_sha256':hashlib.sha256(new).hexdigest(),'changes':applied,'old_bytes_unchanged':True})
(B/'runtime/ARCHIVE_ADAPTER_DERIVATION_001.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'adapters':rows,'guards_permissions_policy_rpc_allowlist_changed':False,'network_actions':0,'new_platform':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
prior=R/'continuation_097/native/generation/results/c018_topology/T037'
inventory=[]
for f in sorted(prior.rglob('*')):
 if f.is_file():
  raw=f.read_bytes();inventory.append({'path':f.relative_to(prior).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
(B/'runtime/PROTECTED_NATIVE_T037_001.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'native_original_root':str(prior),'all_files_byte_bindings':inventory,'bytes_changed':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'derived_adapters':len(rows),'prior_native_files_protected':len(inventory),'same_native_turn':'01a125e2-8336-7ae1-acfb-3c50a1671a35','new_remote_writes':0}))
