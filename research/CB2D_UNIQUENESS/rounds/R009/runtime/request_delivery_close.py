from pathlib import Path
import json,datetime,subprocess,os,time
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
clock=read(R/'RUN_CLOCK.json');gate=read(R/'DISPATCH_GATE.json');life=read(D/'FINAL_NATIVE_LIFECYCLE_AUDIT.json');audit=read(D/'FINAL_FROZEN_AND_PROMPT_AUDIT.json')
first=read(D/'FINAL_MATH_REMOTE_READBACK.json');last=read(D/'FINAL_MATH_CORRECTION_REMOTE_READBACK.json')
assert first['all_equal'] and last['all_equal'] and life['all_completed'] and audit['frozen_all_equal'] and audit['prompt_all_equal']
assert gate['status']=='OPEN_R009' and time.time()<clock['hard_end_epoch']
assert not (R/'WATCHDOG_ERROR.json').exists() and not (R/'WATCHDOG_FINISHED.json').exists() and not (R/'EARLY_CLOSE_REQUEST.json').exists()
armed=read(R/'WATCHDOG_ARMED.json');pid=armed['pid']
command="$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(pid)+"'; if($p){[pscustomobject]@{pid=$p.ProcessId;command=$p.CommandLine;created=$p.CreationDate.ToUniversalTime().ToString('o')} | ConvertTo-Json -Compress}"
x=subprocess.run(['powershell','-NoProfile','-Command',command],capture_output=True,timeout=15);x.check_returncode();assert x.stdout.strip()
observed=json.loads(x.stdout.decode('utf-8-sig'));assert str(ROOT).lower() in observed['command'].lower() and 'production_watchdog.py' in observed['command']
obj={'requested_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],'reason':'TASK section 6 permits CHECKPOINT after substantive distinct attacks with no executable closing input. Original native MAIN005 adjudication is CHECKPOINT; mathematical package and explicit report wording correction are both fixed and exactly read back. No further mathematics or review dispatch.','original_hard_end_utc':clock['hard_end_utc'],'last_math_commit':last['commit'],'initial_math_commit':first['commit'],'native_stages_all_completed':True,'same_goal_status_only_pause_requested':True,'watchdog_observation':observed,'reset_clock':False,'start_next_round':False}
p=R/'EARLY_CLOSE_REQUEST.json';temp=R/'EARLY_CLOSE_REQUEST.json.tmp'
with temp.open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
os.rename(temp,p)
print(json.dumps({'requested_at_utc':obj['requested_at_utc'],'last_math_commit':last['commit'],'goal_pause_not_yet_assumed':True}))
