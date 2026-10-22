"""Request the already armed independent closure after fixed math readback."""
from pathlib import Path
import datetime,json,time
R=Path(__file__).resolve().parent
root=R.parent
clock=json.loads((R/'RUN_CLOCK.json').read_text())
readback=json.loads((root/'delivery/FINAL_MATH_006_REMOTE_READBACK.json').read_text())
freeze=json.loads((root/'results/FINAL_MATHEMATICAL_FREEZE.json').read_text())
assert readback['all_equal'] and freeze['decision']=='CHECKPOINT'
assert not freeze['new_model_research_or_reviews_planned']
assert not (R/'WATCHDOG_FINISHED.json').exists()
for p in (R/'dispatches').glob('*/DISPATCH.json'):
    c=json.loads((p.parent/'COMPLETION.json').read_text());assert c['exit_code']==0 and c['final_exists']
event={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
       'activation_id':clock['activation_id'],'hard_end_unchanged':clock['hard_end_utc'],
       'reason':'TASK-authorized early CHECKPOINT after actual main confluence, substantive different attacks, nonleading NO-GO, same-main final adjudication and exact fixed math remote readback.',
       'math_commit':readback['commit'],'math_remote_all_equal':True,
       'new_model_work_allowed':False,'goal_action_requested':'status-only pause SAME original Goal and read back',
       'owned_tasks':'all native stages naturally completed; controller still verifies registered own PID states',
       'other_project_targets':[]}
with (R/'EARLY_CLOSE_REQUEST.json').open('x',encoding='utf-8') as f:json.dump(event,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps(event))
