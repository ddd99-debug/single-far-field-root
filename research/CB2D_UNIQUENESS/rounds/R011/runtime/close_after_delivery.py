"""Signal the already-armed private stop path only after fixed mathematical delivery.
This does not itself mutate a Goal or restart any service.
"""
from pathlib import Path
import json,hashlib,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
clock=load(R/'RUN_CLOCK.json');publication=load(D/'MATH_FINAL_004_PUBLICATION.json');readback=load(D/'MATH_FINAL_004_REMOTE_READBACK.json')
assert readback['all_equal'] and readback['commit']==publication['commit']
decision=ROOT/'results/frozen/MAIN_003/ROUND_DECISION_003.md';assert decision.is_file()
assert (ROOT/'DECISION.md').is_file(),'Outer adjudication must already be concrete and published'
assert load(R/'DISPATCH_GATE.json')['status']=='OPEN_R011'
completed=[]
for f in sorted((R/'dispatches').glob('*/DISPATCH.json')):
 c=load(f.parent/'COMPLETION.json');assert c['exit_code']==0 and c['final_exists'],f.parent.name
 completed.append({'stage':f.parent.name,**c})
observations=[]
for f in sorted((R/'owned').glob('*.json')):
 e=load(f);cmd="$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(e['pid'])+"'; if($p){[pscustomobject]@{pid=$p.ProcessId;created=$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} | ConvertTo-Json -Compress}"
 raw=subprocess.check_output(['powershell','-NoProfile','-Command',cmd]);q=json.loads(raw.decode('utf-8-sig')) if raw.strip() else None
 same=bool(q and q['created']==e['created'])
 observations.append({'entry_file':f.name,'registered_pid':e['pid'],'observed':q,'same_registered_process_still_present':same})
 assert not same,'A registered own task is still running; do not early-close its unfinished work'
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],'reason':'Mathematically justified bounded-round freeze after two substantive waves and original-main final confluence, with complete X0 still unproved; not a time/quota/file-count target.','decision_file':decision.relative_to(ROOT).as_posix(),'decision_sha256':hashlib.sha256(decision.read_bytes()).hexdigest(),'fixed_math_commit':publication['commit'],'remote_readback_all_equal':True,'all_native_stages_completed':completed,'preclose_owned_observations':observations,'hard_end_utc_unchanged':clock['hard_end_utc'],'request_only_existing_watchdog_path':True,'new_round_authorized':False}
with (R/'EARLY_CLOSE_REQUEST.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'signal_saved':True,'at_utc':record['at_utc'],'native_stages':len(completed),'same_goal_pause_not_yet_claimed':True}))
