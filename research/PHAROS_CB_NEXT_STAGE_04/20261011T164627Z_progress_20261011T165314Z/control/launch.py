from pathlib import Path
import os,json,datetime as dt,subprocess,time,sys
from zoneinfo import ZoneInfo
OPS=Path(__file__).resolve().parent
ROOT=Path('/home/ddd/src/Pharos')
state=json.loads((OPS/'stage.json').read_text());P=Path(state['project_dir'])
lock=os.open(OPS/'launch-once.lock',os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.write(lock,str(os.getpid()).encode());os.close(lock)
assert state['t0_utc'] is None and state['hard_deadline_utc'] is None
assert not (OPS/'STOPPED.json').exists()
assert subprocess.run(['tmux','has-session','-t','=pharos-v3-cb1010'],capture_output=True).returncode!=0
# Native pause capability is exercised on the already-paused original Goal, before activation.
subprocess.run(['python3',str(OPS/'native_goal_control.py'),'pause','--receipt','native-pause-preflight'],check=True)
lf=(OPS/'watchdog.log').open('ab')
watch=subprocess.Popen(['python3',str(OPS/'stage_control.py'),'watch'],cwd=ROOT,stdout=lf,stderr=subprocess.STDOUT,start_new_session=True);lf.close()
for _ in range(50):
 if (OPS/'WATCHDOG_READY.json').exists():break
 time.sleep(.1)
assert watch.poll() is None and (OPS/'WATCHDOG_READY.json').exists()
# T0 is fixed ONCE at the first actual native activation attempt, never retried/reset.
t0=dt.datetime.now(dt.timezone.utc);stop=t0+dt.timedelta(hours=4)
state.update({'t0_utc':t0.isoformat(),'hard_deadline_utc':stop.isoformat(),
't0_beijing':t0.astimezone(ZoneInfo('Asia/Shanghai')).isoformat(),
't_stop_beijing':stop.astimezone(ZoneInfo('Asia/Shanghai')).isoformat(),
'no_new_long_round_after_utc':(t0+dt.timedelta(minutes=225)).isoformat(),
'shutdown_reserve_start_utc':(stop-dt.timedelta(seconds=180)).isoformat(),
't0_basis':'First actual native Goal resume attempt after read preparation and tested independent pause/watchdog readiness; persisted exactly once before activation.',
'status':'STARTING'})
(OPS/'stage.json').write_text(json.dumps(state,indent=2)+'\n');(P/'LIVE_STAGE.json').write_text(json.dumps(state,indent=2)+'\n')
from pharos.execution import layout as L
(P/L.DEADLINE_FILE).write_text(str(stop.timestamp())+'\n')
try:
 result=subprocess.run(['python3',str(OPS/'native_goal_control.py'),'resume','--authorized-stage-resume','--receipt','native-goal-start'],capture_output=True,text=True,timeout=55)
 (OPS/'NATIVE_RESUME_COMMAND.json').write_text(json.dumps({'at_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'returncode':result.returncode,'stdout':result.stdout,'stderr':result.stderr},indent=2))
 assert result.returncode==0,result.stderr
 tmux=subprocess.run(['tmux','new-session','-d','-s','pharos-v3-cb1010','-c',str(P),'-x','180','-y','50','bash',str(OPS/'resume_original_main.sh')],capture_output=True,text=True)
 (OPS/'MAIN_START_COMMAND.json').write_text(json.dumps({'at_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'returncode':tmux.returncode,'stdout':tmux.stdout,'stderr':tmux.stderr,'native_thread_id':state['native_thread_id'],'same_thread_resume':True},indent=2));assert tmux.returncode==0,tmux.stderr
 state['status']='RUNNING';state['main_tmux_launch_utc']=dt.datetime.now(dt.timezone.utc).isoformat()
 (OPS/'stage.json').write_text(json.dumps(state,indent=2)+'\n');(P/'LIVE_STAGE.json').write_text(json.dumps(state,indent=2)+'\n')
 with (OPS/'CONTINUATION_HANDOFF.md').open('a') as f:f.write('\n## ACTUAL START\n'+json.dumps({k:state[k] for k in ['t0_utc','hard_deadline_utc','t0_beijing','t_stop_beijing','status','main_tmux_launch_utc']},indent=2)+'\nNative Goal active confirmed; same-thread CLI launch succeeded. Actual main acknowledgement still requires observed artifact/tool action.\n')
 print(json.dumps(state))
except BaseException:
 subprocess.run(['python3',str(OPS/'stage_control.py'),'finish','actual activation failed; same fixed window not reset'],timeout=120)
 raise
