from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
REC=REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01'
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not (R/'RUN_CLOCK.json').exists(),'Reuse existing clock; never reset'
outer=json.loads((R/'ENTRY_OUTER_THREAD_RETURN.json').read_text(encoding='utf-8'))
parsed=json.loads(next(c['text'] for c in outer['content'] if c['type']=='text'))
turn=parsed['turns'][0];user=next(x for x in turn['items'] if x['type']=='userMessage')
raw=user['content'][0]['text'].encode();(ROOT/'input/USER_REQUEST.md').write_bytes(raw)
put(ROOT/'input/USER_REQUEST_BINDING.json',{'actual_outer_turn_id':turn['id'],'actual_user_message_id':user['id'],'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'source':'actual read_thread public userMessage.content.text encoded UTF-8 without normalization'})
t0=datetime.datetime.now(datetime.timezone.utc);end=t0+datetime.timedelta(hours=6)
put(R/'RUN_CLOCK.json',{'activation_id':turn['id'],'activation_id_basis':'actual R007 outer native turn ID','round':'CB2D-R007','t0_utc':t0.isoformat(),'t0_epoch':t0.timestamp(),'hard_end_utc':end.isoformat(),'hard_end_epoch':end.timestamp(),'max_seconds':21600,'old_windows_resumed':False,'quota_consumption_target':None})
put(R/'DISPATCH_GATE.json',{'status':'PREPARING','at_utc':t0.isoformat(),'activation_id':turn['id']})
code=(REC/'runtime/control_rpc.py').read_text(encoding='utf-8').replace('R006_REVIEW_RECOVERY_01','CB2D-R007').replace('cb2d_recovery_control','cb2d_r007_control')
code=code.replace("if method=='thread/goal/set' and params!={'threadId':GOAL,'status':'paused'}:raise RuntimeError('only status-only pause of bound Goal permitted')", "if method=='thread/goal/set' and params not in ({'threadId':GOAL,'status':'paused'},{'threadId':GOAL,'status':'active'}):raise RuntimeError('Only user-authorized status-only activation/pause of bound Goal permitted')")
code=code.replace('No daemon changes, database access, thread start/resume, or model calls.','No daemon changes, database access, thread start/resume, or model calls. Status-only activation of the existing Goal is authorized by the R007 user request.')
(R/'control_rpc.py').write_text(code,encoding='utf-8')
for name in ['ThreadGoalSetParams.json','ThreadGoalGetParams.json']:
 p=REC/'runtime/schema/v2'/name
 if p.exists():(R/name).write_bytes(p.read_bytes())
put(R/'CONTROL_REUSE.json',{'at_utc':t0.isoformat(),'source':str(REC/'runtime'),'source_watchdog_sha256':hashlib.sha256((REC/'runtime/production_watchdog.py').read_bytes()).hexdigest(),'prior_test_scope':'paused-Goal local independent close only; not active or offline certification','current_adaptation':'same gate/owned process/status-only public RPC; append-only offline retry evidence','new_control_audit':False,'network_note':'USER_REPORTED_NETWORK_INTERRUPTION; old UNKNOWN untouched'})
print(json.dumps({'clock':json.loads((R/'RUN_CLOCK.json').read_text()),'user_bytes':len(raw)}))
