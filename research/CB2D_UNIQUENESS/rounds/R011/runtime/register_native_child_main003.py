"""Additional exact ownership registration for the already-running native child.
No new model, controller restart, Goal mutation, or shared-service change.
"""
from pathlib import Path
import json,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';stage='MAIN_003'
out=R/'dispatches'/stage
assert not (out/'COMPLETION.json').exists(),'No registration needed after completion'
proc=json.loads((out/'PROCESS.json').read_text(encoding='utf-8'))
parent=json.loads((R/'owned'/f'{stage}.json').read_text(encoding='utf-8'))
assert proc['runner_pid']==parent['pid']
cmd="$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(proc['pid'])+"'; if($p){[pscustomobject]@{pid=$p.ProcessId;parent_pid=$p.ParentProcessId;created=$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} | ConvertTo-Json -Compress}"
raw=subprocess.check_output(['powershell','-NoProfile','-Command',cmd]);q=json.loads(raw.decode('utf-8-sig'))
assert q['parent_pid']==parent['pid'],q
assert str(ROOT).lower() in q['command'].lower() and 'codex.exe' in q['command'].lower() and ' exec ' in q['command'].lower()
assert '01a142a8-a0ec-7a13-bc4a-d08725f2f8cf' in q['command']
q.update(role='main',stage=stage,registered_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),registration_kind='additional_actual_native_child_of_registered_wrapper',wrapper_pid=parent['pid'])
with (R/'owned'/f'{stage}_NATIVE_CHILD.json').open('x',encoding='utf-8') as f:json.dump(q,f,ensure_ascii=False,indent=2);f.write('\n')
note={'at_utc':q['registered_at_utc'],'stage':stage,'child_pid':q['pid'],'wrapper_pid':parent['pid'],'reason':'Later launch used a relative run_native.py argument. The existing independent watchdog absolute-root guard would refuse to taskkill that wrapper while active. Register its proven native child, whose actual command carries the absolute R011 root, so the unchanged watchdog can independently stop the model tree. The wrapper additionally closes on the gate/deadline and exits; preserve all real observations.','unchanged_watchdog':True,'unchanged_deadline':True,'new_model_launched':False,'other_project_targets':[]}
with (R/'MAIN_003_CHILD_REGISTRATION_NOTE.json').open('x',encoding='utf-8') as f:json.dump(note,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'stage':stage,'actual_native_child_pid':q['pid'],'actual_parent_pid':q['parent_pid'],'absolute_root_guard_satisfied':True,'new_model_launched':False}))
