"""Signal the armed R012 private stop path after actual fixed mathematical delivery.
No direct Goal mutation, shared-service change, or new research dispatch.
Interrupted stages remain interrupted; no fictitious natural completion.
"""
from pathlib import Path
import json,hashlib,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
clock=load(R/'RUN_CLOCK.json');pub=load(D/'MATH_FINAL_004_PUBLICATION.json');rb=load(D/'MATH_FINAL_004_REMOTE_READBACK.json')
assert rb['all_equal'] and rb['commit']==pub['commit']
decision=ROOT/'results/frozen/MAIN_003/ROUND_DECISION_003.md'
assert decision.is_file() and (ROOT/'DECISION.md').is_file()
assert load(R/'DISPATCH_GATE.json')['status']=='OPEN_R012'
ended=[]
for f in sorted((R/'dispatches').glob('*/DISPATCH.json')):
 stage=f.parent.name;cp=f.parent/'COMPLETION.json';ip=f.parent/'INTERRUPTION.json'
 if cp.exists():
  c=load(cp);assert c['exit_code']==0 and c['final_exists'],stage
  lifecycle=load(f.parent/'PUBLIC_OBSERVATION.json')['lifecycle']
  assert any(x['type']=='turn.completed' for x in lifecycle),stage
  ended.append({'stage':stage,'status':'COMPLETED','receipt':c})
 else:
  assert stage in {'B_001','C_001'} and ip.is_file(),stage
  c=load(ip);assert c['status']=='INTERRUPTED_NOT_COMPLETED' and c['exit_code']==0
  assert c['runner_readback'] is None and c['native_cli_readback'] is None
  assert not c['turn_completed_claimed']
  ended.append({'stage':stage,'status':'LOCALLY_INTERRUPTED_NOT_COMPLETED','receipt':c,'provider_cancellation':'UNKNOWN'})
observations=[]
for f in sorted((R/'owned').glob('*.json')):
 e=load(f)
 cmd="$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(e['pid'])+"'; if($p){[pscustomobject]@{pid=$p.ProcessId;created=$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} | ConvertTo-Json -Compress}"
 raw=subprocess.check_output(['powershell','-NoProfile','-Command',cmd]);q=json.loads(raw.decode('utf-8-sig')) if raw.strip() else None
 same=bool(q and q['created']==e['created']);observations.append({'entry_file':f.name,'registered_pid':e['pid'],'observed':q,'same_registered_process_still_present':same})
 assert not same,'Registered own work is still active; do not early-close unfinished work'
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],'reason':'Bounded freeze after executed distinct source/control/stress attacks, actual original-main cross-confluence and scoped nonleading keep/drop. No complete branch; no paid further source-exclusion input emerged. Not a time/quota/file-count target.','decision_file':decision.relative_to(ROOT).as_posix(),'decision_sha256':hashlib.sha256(decision.read_bytes()).hexdigest(),'fixed_math_commit':pub['commit'],'remote_readback_all_equal':True,'all_native_stages_ended':ended,'preclose_owned_observations':observations,'hard_end_utc_unchanged':clock['hard_end_utc'],'request_only_existing_watchdog_path':True,'new_round_authorized':False}
with (R/'EARLY_CLOSE_REQUEST.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'signal_saved':True,'at_utc':record['at_utc'],'native_stages':len(ended),'same_goal_pause_not_yet_claimed':True}))
