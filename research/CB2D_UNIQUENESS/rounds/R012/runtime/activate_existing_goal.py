from control_rpc import *
R=ROOT/'runtime';assert (R/'WATCHDOG_ARMED.json').exists() and not (R/'WATCHDOG_ERROR.json').exists()
assert not (R/'GOAL_ACTIVATION_READBACK.json').exists(),'Do not repeat successful activation'
c=Client('activation_goal_rpc')
try:
 before=c.request('thread/goal/get',{'threadId':GOAL});main=c.request('thread/read',{'threadId':MAIN,'includeTurns':False})
 assert before['goal']['threadId']==GOAL and before['goal']['status']=='paused'
 assert main['thread']['id']==MAIN
 response=c.request('thread/goal/set',{'threadId':GOAL,'status':'active'})
 after=c.request('thread/goal/get',{'threadId':GOAL})
 assert after['goal']['status']=='active'
 assert before['goal']['createdAt']==after['goal']['createdAt'] and before['goal']['objective']==after['goal']['objective']
 put(R/'GOAL_ACTIVATION_READBACK.json',{'at_utc':now(),'before':before,'set_return':response,'after':after,'main':main,'identity_preserved':True,'authorization':'Current user explicitly requests continuing same Goal for R012','public_interface':'installed app-server thread/goal/set; status only; schema recorded','new_goal_created':False})
 print(json.dumps({'status':after['goal']['status'],'same_goal':GOAL,'same_main':main['thread']['id']},ensure_ascii=False))
finally:c.close()
