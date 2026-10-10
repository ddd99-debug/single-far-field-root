"""Freeze one finite window and derive unchanged read-only input/state adapters."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1];R=B.parents[1]
OLD=R/'continuation_132/CB_COMPACT_FEASIBILITY_01'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(f,o):
 assert not f.exists(),str(f)
 f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
save(B/'runtime/WINDOW_001.json',{'T0':'2026-10-10T12:52:22Z','HARD_END':'2026-10-10T15:52:22Z','T0_local_Asia_Shanghai':'2026-10-10T20:52:22+08:00','HARD_END_local':'2026-10-10T23:52:22+08:00','maximum_minutes':180,'first_convergence_target':'2026-10-10T13:32:22Z','stop_new_exploration_target':'2026-10-10T14:32:22Z','math_and_reviews_closeout_target':'2026-10-10T15:00:22Z','publication_reserve_minutes':52,'quota_burn_target':False,'T0_reset':False})
(B/'CURRENT_GOAL_OBJECTIVE.md').write_bytes((OLD/'CURRENT_GOAL_OBJECTIVE.md').read_bytes())
changes=[('runtime/fetch_task_003.py','runtime/fetch_task_001.py',[
 ('c278c986df24c757239f2679a9c84283c96a594b','8d8bfb162212fdf6d407bfe59ca0eaaa224c92c8'),
 ('4c91b836ce3a5308da2066da9ff28c4045c95fd3','9d314eaa2a617f41d75278fb2b4f30fbf5445e2f'),
 ('CB_COMPACT_FEASIBILITY_01','CB_DEGREE2_LAST_TRIAL_01'),('operation_input_read_003','operation_input_read_001')]),
 ('runtime/start_goal_read_001.py','runtime/start_goal_read_001.py',[
 ('continuation_131/CB_EXACT_MECHANISM_01','continuation_132/CB_COMPACT_FEASIBILITY_01'),
 ('01a11b2c-b42d-7002-990d-e8f3fb00508e','01a11bc0-0df8-7743-8bbd-7644648ac953'),
 ('cb_compact_feasibility01_start_goal_read','cb_degree2_last_trial01_start_goal_read')])]
rows=[]
for src,dst,replacements in changes:
 raw=(OLD/src).read_bytes();s=raw.decode('utf-8')
 for old,new in replacements:
  assert old in s,old
  s=s.replace(old,new)
 f=B/dst;assert not f.exists();f.write_text(s,encoding='utf-8',newline='\n')
 compile(s,str(f),'exec')
 rows.append({'source':str(OLD/src),'source_sha256':sha(raw),'new':dst,'sha256':sha(f.read_bytes()),'replacements':replacements})
save(B/'runtime/BOOTSTRAP_DERIVATION_001.json',{'at':datetime.now(timezone.utc).isoformat(),'adapters':rows,'permission_changes':False,'old_originals_changed':False,'new_Goal':False,'no_model_requests':True})
print(json.dumps({'stage':'CB-DEGREE2-LAST-TRIAL-01','T0':'2026-10-10T12:52:22Z','HARD_END':'2026-10-10T15:52:22Z','read_adapters_prepared':True}))
