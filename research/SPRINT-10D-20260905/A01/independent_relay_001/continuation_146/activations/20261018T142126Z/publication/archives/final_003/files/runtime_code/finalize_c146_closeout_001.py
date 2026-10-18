"""Read-only state audit plus append-only local evidence; no model, Goal mutation or network call."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re
from hard_stop_watchdog import process_time

A=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[1]))
R=A/'runtime'; M=A/'native/generation/results/c146'; C=R/'controller'
def load(p): return json.loads(p.read_bytes().decode('utf-8-sig'))
def now(): return datetime.now(timezone.utc).isoformat()
def fp(b): return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save_once(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f: f.write((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
def copy_once(p,q):
    b=p.read_bytes(); q.parent.mkdir(parents=True,exist_ok=True)
    with q.open('xb') as f: f.write(b)
    assert q.read_bytes()==b

k=load(A/'RUN_CONTRACT.json'); reg=load(R/'ROLE_REGISTRY.json')
done=load(C/'MAIN_LAST_RETURN.json'); stop=load(C/'STOP_EVIDENCE.json')
assert done['turn']['status']=='completed' and done['turn']['error'] is None
assert stop['reason']=='COORDINATOR_CLOSEOUT_AFTER_COMPLETED_AUTHOR'
assert stop['known_turn_id'] is None and reg['native_verifications_inflight']==0
decision=load(R/'COORDINATOR_CLOSEOUT_DECISION_001.json')
assert decision['activation_id']==k['run_id'] and decision['research_stopped'] is True
observations=[]
for role in reg['roles']:
    assert role['state'] in ('completed','stopped','not_started')
    for p in role.get('owned_processes',[]):
        actual=process_time(p['pid']); same=actual==p['creation_time_100ns']
        observations.append({'role':role['role'],'recorded_pid':p['pid'],
          'expected_creation_100ns':p['creation_time_100ns'],'observed_creation_100ns':actual,
          'same_owned_process_alive':same})
        assert not same, 'Owned process still alive; watchdog must remain active'
goal=load(R/'OLD_GOAL_AFTER_READONLY.json'); before=load(C/'OLD_GOAL_BEFORE_METADATA.json')
assert goal['goal_status']=='paused' and before['status']=='paused'
assert goal['objective_sha256']==before['objective_sha256']
assert goal['goal_metadata']['updatedAt']==before['updatedAt']

rows=[]
for line in (M/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip(): continue
    match=re.fullmatch(r'([0-9a-fA-F]{64})\s+(.+)',line)
    assert match,'Unknown author checksum format'
    rel=match[2]; assert '..' not in Path(rel).parts
    b=(M/rel).read_bytes(); assert fp(b)['sha256']==match[1].lower(), 'Author checksum mismatch: '+rel
    rows.append({'path':rel,**fp(b)})
reviews=[]
for number in range(1,5):
    p=M/f'review_{number:03d}'
    acc=load(p/'ACCEPTANCE.json'); req=load(p/'REQUEST_BINDING.json'); ret=load(p/'NATIVE_RETURN_BINDING.json')
    assert acc['actual_verdict']=='correct' and ret['verdict']=='correct'
    assert fp((p/'REQUEST.json').read_bytes())['sha256']==req['request_sha256']==acc['request_sha256']==ret['request_sha256']
    assert fp((p/'NATIVE_VERIFICATION.json').read_bytes())['sha256']==ret['native_verification_sha256']==acc['native_verification_sha256']
    assert acc['T_QN_closed'] is False and acc['general_CB_closed'] is False and acc['new_original_pair_exclusion'] is False
    reviews.append({'path':p.name,'acceptance':acc,'native_return_binding':ret})

copy_once(R/'OLD_GOAL_AFTER_READONLY.json',C/'OLD_GOAL_AFTER_METADATA.json')
copy_once(R/'COORDINATOR_CLOSEOUT_DECISION_001.json',M/'COORDINATOR_CLOSEOUT_DECISION_001.json')
copy_once(R/'observe_old_goal_final_001.py',M/'ops_final_001/observe_old_goal_final_001.py')
copy_once(Path(__file__),M/'ops_final_001/finalize_c146_closeout_001.py')
save_once(M/'FINAL_BYTE_AUDIT.json',{'at':now(),'activation':k['run_id'],
  'purpose':'Exact final author checksum check, not a new mathematical verification',
  'checked_files':rows,'all_equal':True,'old_packets_mutated':False})
ops=[]
for name in ['checkpoints/checkpoint_001_prior_to_convergence/COORDINATOR_DISPATCH_RECORD_001.json',
             'checkpoints/checkpoint_001_prior_to_convergence/SNAPSHOT_CHECKSUMS.sha256']:
    p=M/name; b=p.read_bytes()
    ops.append({'original_path':name,**fp(b),'exact_utf8_text':b.decode('utf-8'),
                'reason':'Preserved duplicate prior-checkpoint evidence; original bytes unchanged'})
save_once(M/'FINAL_OPERATIONAL_RECEIPT.json',{'at':now(),'activation':k['run_id'],
  'records':ops,'no_hidden_transcript':True,'no_retry_of_denied_tools':True,
  'scope':'Exact previously omitted duplicate checkpoint artifacts; no acceptance upgrade'})
state={'at':now(),'activation':k['run_id'],'T0_utc':k['T0_utc'],
  'original_hard_end_utc':k['hard_end_utc'],'deadline_changed':False,
  'native_author':done,'controller_stop':stop,'native_verification_inflight':0,
  'owned_process_observations':observations,'old_goal_readonly':goal,
  'quota_last_observed':load(C/'LATEST_QUOTA.json'),
  'research_status':'STOPPED_AT_BOUNDED_MECHANISM_CHECKPOINT','T_QN':'UNRESOLVED',
  'general_CB':'UNRESOLVED','new_original_pair_exclusion':False,
  'native_acceptances':reviews,'Horizon_Lean_verified':False,
  'outer_coordinator':'closeout only; no new research or review',
  'provider_cancellation':'UNKNOWN; completed native-turn and verifier receipts are available',
  'no_C147':True,'no_automatic_resume':True}
save_once(M/'FINAL_PROCESS_STATE.json',state)
save_once(R/'WATCHDOG_CLOSE.json',{'activation_id':k['run_id'],'at':now(),
  'reason':'All registered native model roles completed/stopped; exact owned process identities absent; manual final archive underway'})
print(json.dumps({'at':now(),'author_completed':done['at'],'owned_model_processes_alive':0,
  'native_verifications_inflight':0,'old_goal':'paused','author_files_checked':len(rows),
  'native_reviews_bound':len(reviews),'watchdog_close_requested':True,'model_calls':0,'Goal_mutations':0}))
