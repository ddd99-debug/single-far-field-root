"""Final nonmodel read-only native state observation; no turn/start or Goal mutation."""
from pathlib import Path
source=(Path(__file__).resolve().parent/'native_controller_001.py').read_text(encoding='utf-8')
prefix=source.split("try:\n rpc('initialize'",1)[0]
assert "C=R/'runtime/controller';C.mkdir()" in prefix
prefix=prefix.replace("C=R/'runtime/controller';C.mkdir()","C=R/'runtime/final_readonly_state_001';C.mkdir()")
exec(compile(prefix,__file__,'exec'))
try:
    rpc('initialize',{'clientInfo':{'name':'c138_final_readonly_state','version':'1.0'},'capabilities':{'experimentalApi':True}})
    send({'method':'initialized','params':{}})
    goal=rpc('thread/goal/get',{'threadId':K['old_topology_goal']}).get('goal',{})
    save('OLD_GOAL_AFTER_METADATA.json',{'at':now(),'thread_id':K['old_topology_goal'],**{k:goal.get(k) for k in ('status','createdAt','updatedAt','tokensUsed')},'objective_sha256':hashlib.sha256(goal.get('objective','').encode()).hexdigest(),'read_only':True})
    rows=[]
    for role,identity in [('author','01a13dee-08f2-7731-b329-f80dd21947a9'),('helper','01a13dfe-9d34-7aa2-b73c-118347d6b403'),('verifier001','01a13e21-c0c7-7e60-af98-ca1341a02776'),('verifier002','01a13e47-a93b-7901-8072-c469b502f1ae')]:
        try:
            t=rpc('thread/read',{'threadId':identity,'includeTurns':True})['thread']
            rows.append({'role':role,'id':identity,'status':t.get('status'),'last_turns':[{k:x.get(k) for k in ('id','status','error')} for x in t.get('turns',[])[-2:]]})
        except Exception as error:
            rows.append({'role':role,'id':identity,'status':'UNKNOWN','read_error':str(error)})
    current=R/'runtime/controller_recovery_002'
    state={'at':now(),'read_only':True,'T0_utc':K['T0_utc'],'hard_end_utc':K['hard_end_utc'],'old_goal_status':goal.get('status'),'old_goal_mutated':False,'new_goal_created':False,'threads':rows,
        'current_controller_stop':json.loads((current/'STOP_EVIDENCE.json').read_bytes()) if (current/'STOP_EVIDENCE.json').exists() else None,
        'current_controller_process_exit':json.loads((current/'PROCESS_EXIT.json').read_bytes()) if (current/'PROCESS_EXIT.json').exists() else None,
        'native_verification002_returned':(O/'review_002/ACTUAL_RESPONSE.json').is_file(),'provider_cancellation':'UNKNOWN','no_C139':True}
    save('FINAL_RUNTIME_STATE.json',state)
    (O/'FINAL_RUNTIME_STATE_INDEX.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (O/'OLD_GOAL_FINAL_PUBLIC.json').write_bytes((C/'OLD_GOAL_AFTER_METADATA.json').read_bytes())
    print(json.dumps({'old_goal_status':goal.get('status'),'threads':rows,'no_model_turn_requested':True},ensure_ascii=False),flush=True)
finally:
    p.stdin.close()
    try:p.wait(timeout=20);save('PROCESS_EXIT.json',{'at':now(),'pid':p.pid,'exit_code':p.returncode})
    except subprocess.TimeoutExpired:save('PROCESS_REMAINS.json',{'at':now(),'pid':p.pid,'not_killed':True,'status':'UNKNOWN'})
