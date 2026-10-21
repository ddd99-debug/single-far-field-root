"""Rebind a checkpointed controller, never a duplicate activation/author.
Run --settle only once SAVE_BOUNDARY_READY exists and anchor is positive.
Run --launch only after old owned process identities are absent.
"""
from pathlib import Path
from datetime import datetime,timezone
import sys,os,json,time,hashlib,subprocess,ctypes
A=Path(__file__).resolve().parents[2];R=A/'runtime';D=R/'goal_amendment';O=A/'native/generation/results/c157'
sys.path.insert(0,str(R))
from hard_stop_watchdog import process_time
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def atomic(p,v):
 q=p.with_suffix(p.suffix+'.tmp');q.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(q,p)
expected={46320:134370282276056631,50604:134370282277278312,50968:134370282702976280,19040:134370301288383767}
if '--settle' in sys.argv:
 b=json.loads((D/'SAVE_BOUNDARY_READY.json').read_bytes())
 assert b['activation_id']=='C157_20261021T031027Z' and b['pid']==19040
 assert not (O/'FREQUENCY_SURFACE_RUN_001.jsonl').exists()
 cert=json.loads((O/'ANCHOR_SUBBOX_CERTIFICATE_003.json').read_bytes())
 assert cert['advertised_strict_margin'][0]>0
 live=json.loads((R/'controller002/LIVE_STATUS.json').read_bytes())
 assert live['turn_id'] is None and live['main_returned']
 assert process_time(46320)==expected[46320] and process_time(50604)==expected[50604]
 assert process_time(50968) is None,'Anchor process not yet exited; preserve it.'
 atomic(D/'SAFE_BOUNDARY_SETTLE_REQUEST.json',{'at':now(),'boundary':b,
  'anchor_certificate_sha256':sha(O/'ANCHOR_SUBBOX_CERTIFICATE_003.json'),
  'current_turn':live,'owned_processes':expected,
  'reason':'Apply user-authorized no-deadline amendment and bind Goal through the same native single writer; no mathematical work interrupted.',
  'full_wall_computation_started':False})
 atomic(R/'commands/090_goal_amendment_checkpoint_stop.json',{'action':'stop',
  'reason':'GOAL_AMENDMENT_SAFE_BOUNDARY_SINGLE_WRITER_REBIND_NO_MATH_INTERRUPTED'})
 print(json.dumps({'state':'CHECKPOINT_STOP_REQUESTED','at':now()}))
elif '--launch' in sys.argv:
 states={pid:process_time(pid) for pid in expected}
 assert all(v is None for v in states.values()),states
 assert (R/'controller002/PROCESS_EXIT.json').exists()
 reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
 assert all(r['state'] in ('completed','stopped','not_started') for r in reg['roles'])
 assert reg['native_verifications_inflight']==0
 if not (R/'WATCHDOG_CLOSE.json').exists():
  atomic(R/'WATCHDOG_CLOSE.json',{'at':now(),'activation_id':'C157_20261021T031027Z',
    'reason':'User goal-driven amendment retires actual old fixed-deadline guard at saved computation boundary.'})
 deadline=time.monotonic()+10
 while process_time(28040) is not None and time.monotonic()<deadline:time.sleep(.1)
 assert process_time(28040) is None and (R/'watchdog/CLOSED.json').exists()
 old=(A/'RUN_CONTRACT.json').read_bytes()
 backup=D/'RUN_CONTRACT.pre_goal_amendment.json'
 assert not backup.exists()
 backup.write_bytes(old);K=json.loads(old)
 assert K['T0_utc']=='2026-10-21T03:10:27.046261+00:00'
 for key in ('hard_end_utc','entry_gate_utc','freeze_priority_utc','closeout_utc','research_cutoff_utc','fresh_latest_start_utc'):
  K[key]=None
 K.update(fixed_research_deadline=None,fixed_research_duration_hours=None,
  fixed_substantive_repair_attempt_cap=None,forced_hour_based_route_switch=False,
  elapsed_time_is_provenance_only=True,amendment_commit='bacb482f252ff18eca4e468414f1781671df81d4',
  quota_stop_remaining_percent=0,native_verifier_timeout_seconds=None,
  status='GOAL_AMENDMENT_REBINDING',old_goal_readonly=True,mathematical_checkpoints_seconds=[])
 # 5% was a local fixed-clock reserve, not an authorized spending target or a real
 # account limit. The amendment removes premature stop-to-reserve behavior.
 atomic(A/'RUN_CONTRACT.json',K)
 reg['hard_end_utc']=None;reg['fixed_research_deadline']=None
 atomic(R/'ROLE_REGISTRY.json',reg)
 py='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
 started=[]
 for name,stem in [('goal_resource_guard_003.py','resource_guard003'),('native_controller_003.py','controller003')]:
  if name.startswith('native'):
   ready=R/'resource_guard003/READY.json'
   end=time.monotonic()+10
   while not ready.exists() and time.monotonic()<end:time.sleep(.1)
   assert ready.exists()
  out=(R/(stem+'_stdout.txt')).open('x',encoding='utf8')
  err=(R/(stem+'_stderr.txt')).open('x',encoding='utf8')
  p=subprocess.Popen([py,'-X','utf8','-B',str(R/name)],cwd=R,
       stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
  out.close();err.close()
  started.append({'kind':stem,'pid':p.pid,'creation_time_100ns':process_time(p.pid),
       'script':str(R/name),'script_sha256':sha(R/name)})
 atomic(D/'SAME_CONTROL_SESSION_REBIND_LAUNCH.json',{'at':now(),
  'activation_id':K['run_id'],'author_thread':K['author_thread'],
  'old_processes_absent':states,'old_guard_closed':json.loads((R/'watchdog/CLOSED.json').read_bytes()),
  'processes':started,'new_author_created':False,'new_activation_created':False,
  'fixed_research_deadline':None,'T0_preserved':K['T0_utc'],
  'quota_policy':'No consumption target. Stop on actual ordinary-usage denial, zero remaining, epoch/ownership/permission failure or user instruction. No 5% early research-stop reserve.',
  'old_archiver':'Existing owned idle nonmodel archive waiter has no clock trigger of its own; retained until genuine final archive marker.',
  'native_timeout':'Installed verification API default 0/None unchanged; former declared 3600 was not actual timeout.',
  'goal_binding':'PENDING_ACTUAL_CONTROLLER003_RETURN'})
 print(json.dumps({'state':'SAME_NATIVE_CONTROLLER_REBOUND_PENDING_GOAL','processes':started}))
else:raise SystemExit('Use --settle or --launch')

