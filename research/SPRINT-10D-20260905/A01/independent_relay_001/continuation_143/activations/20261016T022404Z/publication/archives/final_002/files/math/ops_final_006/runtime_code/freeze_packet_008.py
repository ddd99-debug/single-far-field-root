from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];G=A/'native/generation';M=G/'results/c143'
sha=lambda b:hashlib.sha256(b).hexdigest()
O=M/'ops_controller_race_005';O.mkdir(exist_ok=False)
for rel,name in [('runtime/controller_recovery_004/CONTROLLER_ERROR.json','CONTROLLER_ERROR.json'),('runtime/controller_recovery_004/PROCESS_EXIT.json','PROCESS_EXIT.json'),('runtime/commands/076_actual_loop_obstruction_candidate.json','ACTUAL_ATTEMPTED_COMMAND_076.json')]:
 b=(A/rel).read_bytes();(O/name).write_bytes(b)
(O/'SCOPE.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'native_author_turn_completed_utc':'2026-10-16T09:41:36.583828Z','late_steer_guard_failed_utc':'2026-10-16T09:41:51.114233Z','actual_043_delivery_to_author':False,'owned_app_server_exit_code':0,'no_permission_refusal':True,'no_author_restart':True,'candidate008_origin':'coordinator explicit proof; author did not read or verify','old_goal_mutated':False},indent=2)+'\n',encoding='utf8')
rows=[]
items=[('results/c143/'+x,'carrying_packet') for x in ['STATEMENT_PACKET_008.md','PROOF_PACKET_008.md','DEPENDENCIES_PACKET_008.md']]
items += [('data/c143.refs/COORDINATOR_QUARTIC_LOOP_OBSTRUCTION_043.md','noncarrying_coordinator_candidate_origin'),('results/c143/journal/035_actual_quartic_odd_loop_test.md','noncarrying_previous_loop_test')] if (M/'journal/035_actual_quartic_odd_loop_test.md').exists() else [('data/c143.refs/COORDINATOR_QUARTIC_LOOP_OBSTRUCTION_043.md','noncarrying_coordinator_candidate_origin')]
items += [('data/c143.refs/TASK.md','noncarrying_original_task_context'),('results/c143/ops_controller_race_005/SCOPE.json','noncarrying_operational_provenance')]
for rel,role in items:
 b=(G/rel).read_bytes();rows.append({'path':rel,'bytes':len(b),'sha256':sha(b),'role':role})
ready={'created_utc':datetime.now(timezone.utc).isoformat(),'problem_id':'c143','packet_version':'008','ready_for_independent_review':True,'independent_acceptance':False,'candidate_author':'coordinator; original native author not claimed as author of008','review_target':'T_fixed_source_quartic_loop_obstruction','files':rows,'T_Q1':'UNRESOLVED','general_CB':'UNRESOLVED','new_physical_competitor_exclusion':False}
(M/'REVIEW_READY_008.json').write_text(json.dumps(ready,indent=2)+'\n',encoding='utf8')
(M/'PACKET_008_CHECKSUMS.sha256').write_text(''.join(x['sha256']+'  '+x['path']+'\n' for x in rows),encoding='utf8')
p=A/'runtime/prepare_review_008.py'; assert not p.exists()
p.write_text((A/'runtime/prepare_review_007.py').read_text(encoding='utf8').replace('007','008').replace("'author_still_researching':True","'author_still_researching':False"),encoding='utf8')
print(json.dumps({'ready':True,'files':rows[:3],'source_count':len(rows)}))

