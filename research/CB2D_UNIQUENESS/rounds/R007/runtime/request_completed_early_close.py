"""Ask the already armed independent controller to close only this completed round."""
from publication import *
import os
audit=json.loads((D/'COMPLETED_RUN_AUDIT.json').read_text(encoding='utf-8'))
decision=json.loads((D/'FINAL_MATHEMATICAL_DECISION.json').read_text(encoding='utf-8'))
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
assert audit['all_native_turns_completed'] and audit['all_local_runner_exit_codes_zero']
assert decision['decision']=='BOUNDED_FREEZE_R007'
assert decision['original_main_final_read'] and decision['nonleading_challenge_read']
assert decision['new_round_authorized'] is False
proof=ROOT/decision['original_main_final_path']
assert hashlib.sha256(proof.read_bytes()).hexdigest()==decision['original_main_final_sha256']
target=R/'EARLY_CLOSE_REQUEST.json';assert not target.exists()
pending=target.with_suffix('.json.tmp')
put(pending,{'at_utc':now(),'activation_id':clock['activation_id'],
 'reason':'Mathematically justified bounded freeze after additional actual-source attacks, original-main synthesis and frozen nonleading challenge.',
 'mathematical_decision_sha256':hashlib.sha256((D/'FINAL_MATHEMATICAL_DECISION.json').read_bytes()).hexdigest(),
 'all_native_turns_already_completed':True,'original_deadline_unchanged':clock['hard_end_utc'],
 'requested_actions':['close and read back dispatch gate','stop only registered owned tasks','pause and read back same existing Goal'],
 'no_other_project_actions':True,'do_not_start_R008':True})
os.replace(pending,target)
print(json.dumps({'requested_at_utc':now(),'independent_controller_trigger_written':True}))
