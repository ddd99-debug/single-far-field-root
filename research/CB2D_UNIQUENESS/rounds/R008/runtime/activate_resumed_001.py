from control_rpc import *
R=ROOT/'runtime';C=R/'resumption_001'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
assert time.time()<clock['hard_end_epoch']-1800
assert (C/'WATCHDOG_ARMED.json').is_file() and not (C/'WATCHDOG_ERROR.json').exists()
assert not (C/'GOAL_ACTIVATION_READBACK.json').exists()
armed=json.loads((C/'WATCHDOG_ARMED.json').read_text(encoding='utf-8'))
check=subprocess.run(['powershell','-NoProfile','-Command',"$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(armed['pid'])+"'; if($p){$p.CommandLine}"],capture_output=True,timeout=10)
assert 'production_watchdog_resumed_001.py' in check.stdout.decode(errors='replace')
c=Client('resumption_001/activation_goal_rpc')
try:
    before=c.request('thread/goal/get',{'threadId':GOAL})
    main=c.request('thread/read',{'threadId':MAIN,'includeTurns':False})
    assert before['goal']['threadId']==GOAL and before['goal']['status']=='paused'
    assert main['thread']['id']==MAIN
    response=c.request('thread/goal/set',{'threadId':GOAL,'status':'active'})
    after=c.request('thread/goal/get',{'threadId':GOAL})
    assert after['goal']['status']=='active'
    assert before['goal']['createdAt']==after['goal']['createdAt'] and before['goal']['objective']==after['goal']['objective']
    put(C/'GOAL_ACTIVATION_READBACK.json',{'at_utc':now(),'before':before,'set_return':response,'after':after,'main':main,'identity_preserved':True,'authorization':'input/RESUMPTION_AUTHORIZATION_001.md','same_activation':clock['activation_id'],'original_deadline':clock['hard_end_utc'],'clock_reset':False,'new_goal_created':False})
    put(C/'DISPATCH_GATE.json',{'status':'OPEN_R008','at_utc':now(),'activation_id':clock['activation_id'],'resumption_id':'RESUMPTION_001','deadline_unchanged':clock['hard_end_utc']})
    print(json.dumps({'status':after['goal']['status'],'same_goal':GOAL,'same_main':MAIN,'deadline_unchanged':clock['hard_end_utc']}))
finally:c.close()
