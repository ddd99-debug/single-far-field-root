"""Acknowledge only the already published and byte-read-back final_001 archive."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A/'publication'
O=A/'native/generation/results/c145/ops_archive_recovery_001'
def load(p):return json.loads(p.read_bytes().decode('utf-8-sig'))
last=load(P/'LAST_PUBLICATION.json')
rpath=Path(last['readback_file']);r=load(rpath)
assert rpath.parent.name=='final_001'
assert r['head']==last['head'] and r['remote_all_bytes_equal'] is True
assert r['exact_additions_only'] and r['C064_absent'] and r['PR91_preserved']
assert r['local_head_index_branch_policy_preserved']
obs=load(O/'NONMODEL_PUBLIC_RECEIPT.json')
assert all(x['same_owned_process_alive'] is False for x in obs['observed_processes'])
receipt={'at':datetime.now(timezone.utc).isoformat(),'activation':'C145_20261017T013338Z',
 'generator':'NONMODEL_EXISTING_BYTE_ARCHIVE_ACK','head':last['head'],
 'readback_file':str(rpath),'readback_sha256':hashlib.sha256(rpath.read_bytes()).hexdigest(),
 'remote_all_bytes_equal':True,'verified_payload_files':len(r['files']),
 'observed_owned_model_processes_alive':False,'observed_deadline_archiver_alive':False,
 'deadline_archiver_exit_cause':'UNKNOWN; no synthetic CLOSED receipt or process restart',
 'old_goal_last_observation':obs['old_goal_last_readonly']['goal_status'],
 'old_goal_new_observation_performed':False,'Goal_mutations':0,'new_model_requests':0,
 'mathematical_status':'NOT_REASSESSED; use frozen C145 RESULT and exact review scopes',
 'following_archive':'terminal_receipt_001 will append this acknowledgment and public receipt bytes',
 'no_next_round':True}
b=(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode()
for dest in [P/'FINAL_ARCHIVE_DONE.json',O/'FINAL_ARCHIVE_PUBLIC_ACK.json']:
    with dest.open('xb') as f:f.write(b)
with (O/Path(__file__).name).open('xb') as f:f.write(Path(__file__).read_bytes())
print(json.dumps({'head':last['head'],'ack_saved':True,'payload_readback_files':len(r['files'])}))

