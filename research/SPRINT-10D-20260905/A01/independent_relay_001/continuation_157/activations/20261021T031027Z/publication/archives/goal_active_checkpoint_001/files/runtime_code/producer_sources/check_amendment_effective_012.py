from pathlib import Path
from datetime import datetime,timezone
import sys,json,hashlib
A=Path(__file__).resolve().parents[2];R=A/'runtime';D=R/'goal_amendment';O=A/'native/generation/results/c157'
sys.path.insert(0,str(R));from goal_resource_guard_003 import process_time
now=lambda:datetime.now(timezone.utc).isoformat()
K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
assert K['hard_end_utc'] is None and K['fixed_research_deadline'] is None
assert all(K[k] is None for k in ('entry_gate_utc','freeze_priority_utc','closeout_utc','research_cutoff_utc','fresh_latest_start_utc'))
assert K['fixed_substantive_repair_attempt_cap'] is None
old={p:process_time(p) for p in [28040,46320,50604,50968,19040,13868,17624]}
assert all(v is None for v in old.values())
guard=json.loads((R/'resource_guard003/READY.json').read_bytes())
assert process_time(guard['pid'])==guard['creation_time_100ns']
controller=json.loads((D/'CONTROLLER004_LAUNCH.json').read_bytes())
assert process_time(controller['pid'])==controller['creation_time_100ns']
start=json.loads((O/'AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl').read_text().splitlines()[0])
pid=start['pid'];created=process_time(pid);assert created is not None
files=[R/'native_controller_004.py',R/'goal_resource_guard_003.py',
       O/'serial_full_after_goal_002.py',O/'run_frequency_surface_001.py',R/'verifier_gate/native_cli_bridge.py']
for p in files:
 s=p.read_text(encoding='utf8')
 assert "datetime.fromisoformat(K['hard_end_utc'])" not in s
 assert 'datetime.fromisoformat(K["hard_end_utc"])' not in s
 assert 'freeze deadline: preserve partial log' not in s
record={'at':now(),'activation_id':K['run_id'],'owner':'original C157 root coordinator / same native author control',
 'T0_utc':K['T0_utc'],'actual_goal_id':K['goal_id'],'fixed_research_deadline':None,
 'fixed_substantive_repair_attempt_cap':None,'former_clock_processes':old,
 'old_watchdog_closed':json.loads((R/'watchdog/CLOSED.json').read_bytes()),
 'actual_controller':controller,'actual_resource_guard':guard,
 'active_control_sources':{str(p.relative_to(A)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
 'actual_serial_computation':{'pid':pid,'creation_time_100ns':created,'source':start,
   'mathematical_evaluator_unchanged':True,'model_role':False},
 'native_auto_continuation_correction':'NATIVE_GOAL_AUTO_CONTINUATION_CORRECTION_010.json',
 'active_model_roles_observed':2,'native_verifications_inflight':0,
 'provider_internal_requests':'UNKNOWN','old_goal_observation':'controller004/OLD_GOAL_BEFORE_METADATA.json',
 'first_unproved':'All 192 J5 surface stripes and continuous G,T bounds -> positive actual full-box margin.',
 'next':'Finish the same frozen serial certificate; freeze complete target and dependencies, then nonauthor native review.',
 'idle_legacy_archiver':'34424 has no clock test; no old watchdog remains able to emit its HARD_STOP trigger.',
 'scope':'No permission/configuration/shared-service/old Goal change; no repeated author or source fit.'}
(D/'AMENDMENT_EFFECTIVE_EVIDENCE_012.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(R/'OWNED_COMPUTATION_OBSERVATION_003.json').write_text(json.dumps({'at':record['at'],'activation_id':K['run_id'],'processes':[record['actual_serial_computation']]},indent=2)+'\n',encoding='utf8')
print(json.dumps({k:record[k] for k in ('at','activation_id','actual_goal_id','fixed_research_deadline','active_model_roles_observed','native_verifications_inflight','first_unproved')}))

