"""Trigger the already-armed independent close path after fixed math readback."""
from pathlib import Path
import json,datetime,hashlib,time
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'runtime'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
clock=read(RT/'RUN_CLOCK.json')
assert time.time()<clock['hard_end_epoch']
assert not (RT/'EARLY_CLOSE_REQUEST.json').exists()
assert read(RT/'DISPATCH_GATE.json')['status']=='OPEN_R010'
pub=read(ROOT/'delivery/MATH_FINAL_PUBLICATION.json');back=read(ROOT/'delivery/MATH_FINAL_REMOTE_READBACK.json')
assert back['all_equal'] and pub['commit']==back['commit']
decision=read(ROOT/'delivery/FINAL_MATH_DECISION_BINDING.json')
assert decision['decision']=='CHECKPOINT'
stages=[]
for d in sorted((RT/'dispatches').iterdir()):
 if not (d/'DISPATCH.json').exists():continue
 c=read(d/'COMPLETION.json');obs=read(d/'PUBLIC_OBSERVATION.json')
 assert c['exit_code']==0 and c['final_exists'] and any(e.get('type')=='turn.completed' for e in obs['lifecycle'])
 stages.append({'stage':d.name,'completed_at_utc':c['at_utc']})
data={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],'reason':'Authorized TASK early CHECKPOINT after actual two-stage attacks, original-main mathematical confluence and fresh scoped nonauthor challenge; no complete branch claimed','decision_sha256':hashlib.sha256((ROOT/'DECISION.md').read_bytes()).hexdigest(),'fixed_math_commit':pub['commit'],'fixed_math_remote_readback_all_equal':True,'normal_completed_roles':stages,'request':'Close dispatch, stop only owned tasks, pause same Goal and read back via already-armed independent controller','no_new_research_after_request':True,'hard_end_unchanged':clock['hard_end_utc'],'automatic_R011':False}
with (RT/'EARLY_CLOSE_REQUEST.json').open('x',encoding='utf-8') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'early_close_requested_at_utc':data['at_utc'],'roles_normal_completed':len(stages),'pause_not_yet_claimed':True}))
