"""Map actual FINAL_READY field names to unchanged completed-role requirements.
No original adapter, evidence, guard, permission or shared configuration changes.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
B=Path(__file__).resolve().parents[1]
H=B/'runtime/publication'
src=H/'curate_private_stage_003.py';dest=H/'curate_private_stage_004.py'
assert not dest.exists()
old=src.read_bytes();s=old.decode('utf-8')
before="assert manifest['native_final_stage']=='CB-DEGREE2-LAST-TRIAL-01' and ready['problem_id']=='c018_topology/T038' and ready['same_native_goal']==manifest['native_id'] and ready['safe_to_pause'] and ready['all_owned_roles_completed_normally_closed'] and ready['owned_pending_requests']==0"
after="""assert manifest['native_final_stage']=='CB-DEGREE2-LAST-TRIAL-01' and ready['problem_id']=='c018_topology/T038' and ready['same_native_goal_reference']==manifest['native_id'] and ready['safe_to_pause'] and ready['owned_pending_requests']==0
assert {r['role'] for r in ready['owned_roles']}=={'A','B','C','R1','R2'}
for role in ready['owned_roles']:
    close_raw=(N/role['close_return']).read_bytes()
    assert sha(close_raw)==role['sha256']
    close=json.loads(close_raw)
    response=close.get('result',close.get('return'))
    assert 'completed' in response['previous_status'],role['role']
for name,digest in ready['hashes'].items():assert sha((N/name).read_bytes())==digest,name"""
assert s.count(before)==1
dest.write_bytes(s.replace(before,after).encode('utf-8'))
rec={'at':datetime.now(timezone.utc).isoformat(),'purpose':'Bind actual final-ready schema and exact completed close receipts, not guessed field names','source':str(src),'source_sha256':hashlib.sha256(old).hexdigest(),'derived':str(dest),'derived_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'original_source_unchanged':src.read_bytes()==old,'private_guard_unchanged':True,'root_approval_checks_unchanged':True,'mathematical_evidence_unchanged':True,'remote_writes':0}
out=B/'runtime/ACTUAL_READY_SCHEMA_CURATION_DERIVATION_004.json'
assert not out.exists();out.write_text(json.dumps(rec,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(rec))
