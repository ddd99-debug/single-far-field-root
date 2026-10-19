from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';C=R/'resumption_001'
assert not C.exists(),'No duplicate resumption controller'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
assert datetime.datetime.now(datetime.timezone.utc).timestamp()<clock['hard_end_epoch']-1800
assert json.loads((R/'DISPATCH_GATE.json').read_text())['status']=='CLOSED'
assert (R/'WATCHDOG_FINISHED.json').is_file()
auth=ROOT/'input/RESUMPTION_AUTHORIZATION_001.md'
assert '通知三维聊天并继续 R008 原剩余时窗' in auth.read_text(encoding='utf-8')
C.mkdir()
def write(p,text):
    with p.open('x',encoding='utf-8',newline='') as f:f.write(text)
def put(p,o):write(p,json.dumps(o,ensure_ascii=False,indent=2)+'\n')
watch=(R/'production_watchdog.py').read_text(encoding='utf-8')
watch=watch.replace("R=ROOT/'runtime';clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))", "BASE=ROOT/'runtime';R=BASE/'resumption_001';clock=json.loads((BASE/'RUN_CLOCK.json').read_text(encoding='utf-8'))")
watch=watch.replace("(R/'owned').glob", "(BASE/'owned').glob")
watch=watch.replace("Client('production_goal_rpc')", "Client('resumption_001/production_goal_rpc')")
watch=watch.replace("Client('pause_retry_'+str(attempt))", "Client('resumption_001/pause_retry_'+str(attempt))")
assert "(BASE/'RUN_CLOCK.json')" in watch and "(BASE/'owned').glob" in watch
wp=R/'production_watchdog_resumed_001.py';write(wp,watch)
runner=(R/'run_native.py').read_text(encoding='utf-8')
runner=runner.replace("ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'", "ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';C=R/'resumption_001'")
for name in ['DISPATCH_GATE.json','WATCHDOG_ERROR.json','WATCHDOG_FINISHED.json','WATCHDOG_ARMED.json']:
    runner=runner.replace("(R/'"+name+"')", "(C/'"+name+"')")
runner=runner.replace("'production_watchdog.py' in watchdog", "'production_watchdog_resumed_001.py' in watchdog")
assert "(C/'WATCHDOG_ARMED.json')" in runner and "(R/'RUN_CLOCK.json')" in runner
rp=R/'run_native_resumed_001.py';write(rp,runner)
for p in [wp,rp]:compile(p.read_text(encoding='utf-8'),str(p),'exec')
o={'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'resumption_id':'RESUMPTION_001','same_activation':clock,'authorization_sha256':hashlib.sha256(auth.read_bytes()).hexdigest(),'new_main_or_goal':False,'original_stop_receipts_unchanged':True,'clock_reset':False,'time_added_seconds':0,'controller_receipts_directory':'runtime/resumption_001','wrappers':[{'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [wp,rp]]}
put(C/'PREPARATION.json',o);print(json.dumps(o,ensure_ascii=True))
