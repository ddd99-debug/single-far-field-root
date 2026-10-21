from pathlib import Path
import json,hashlib
A=Path(__file__).resolve().parents[1]
C=A/'runtime/controller001'
assert (C/'EXIT.json').exists(),'Do not duplicate author controller'
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());assert K['author_thread']=='01a15d91-84b5-7412-9695-2251e97f48f3'
s=(A/'runtime/native_controller_001.py').read_text(encoding='utf8')
s=s.replace("'runtime/controller001'","'runtime/controller002'").replace('896a0166b774037a','6257d9e8f63c0f2b')
s=s.replace("kr.CloseHandle.argtypes=[wintypes.HANDLE]","kr.CloseHandle.argtypes=[wintypes.HANDLE]\nkr.GetProcessTimes.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.FILETIME),ctypes.POINTER(wintypes.FILETIME),ctypes.POINTER(wintypes.FILETIME),ctypes.POINTER(wintypes.FILETIME)]")
start=s.index(" assert K['actual_author_dispatched']is False")
end=s.index(" seen=set()",start)
new=''' assert K['actual_author_dispatched'] is True and K.get('goal_id')==K['author_thread']
 tid=K['author_thread']
 prior=rpc('thread/goal/get',{'threadId':tid});save('GOAL_BEFORE_RECONNECT.json',{'at':now(),'return':prior})
 assert prior['goal']['status']=='active' and K['activation_id'] in prior['goal']['objective']
 r=rpc('thread/resume',{'threadId':tid,'cwd':str(G),'model':'gpt-6-astra','serviceTier':'priority','config':overrides})
 assert r['thread']['id']==tid and r.get('model')=='gpt-6-astra' and r.get('reasoningEffort')=='ultra'
 save('AUTHOR_THREAD_RESUME.json',{'at':now(),**{k:r.get(k)for k in ['model','modelProvider','serviceTier','cwd','approvalPolicy','sandbox','reasoningEffort']},'thread':{k:r['thread'].get(k)for k in ['id','status','cwd','modelProvider']},'provider_attestation':'UNKNOWN'})
 wait_until=time.monotonic()+3
 while time.monotonic()<wait_until:
  try:l=q.get(timeout=.15)
  except queue.Empty:continue
  if l is None:raise RuntimeError('appserver EOF before continuation')
  notice(json.loads(l))
 prompt=(A/'prompts/AUTHOR_002_RUNTIME_REPAIR.md').read_text(encoding='utf8')
 if turn:
  req={'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':prompt}]}
  method='turn/steer'
 else:
  req={'threadId':tid,'model':'gpt-6-astra','effort':'ultra','serviceTier':'priority','input':[{'type':'text','text':prompt}]}
  method='turn/start'
 save('ACTUAL_AUTHOR_CONTINUE_REQUEST.json',{'at':now(),'method':method,'params':req,'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()})
 rr=rpc(method,req);save('ACTUAL_AUTHOR_CONTINUE_RETURN.json',{'at':now(),'return':rr})
 if method=='turn/start':turn=rr['turn']['id']
 back=rpc('thread/goal/get',{'threadId':tid});save('GOAL_READBACK.json',{'at':now(),'return':back})
 assert back['goal']['status']=='active' and back['goal']['objective']==prior['goal']['objective']
 save('GOAL_BINDING.json',{'at':now(),'activation_id':K['activation_id'],'goal_id':tid,'status':'active','fixed_research_deadline':None,'new_goal_created':False,'new_author_created':False,'same_existing_native_author_resumed':True,'old_goal_mutations':0,'readback':'GOAL_READBACK.json'})
 K.update(status='ACTIVE_SAME_AUTHOR_RUNTIME_REPAIRED',native_runtime=exe,goal_status='active');atomic(A/'RUN_CONTRACT.json',K);registry('active')
 print(json.dumps({'activation_id':K['activation_id'],'author_thread':tid,'goal_id':tid,'goal_status':'active','turn_id':turn,'fixed_research_deadline':None,'runtime':exe}),flush=True)
'''
s=s[:start]+new+s[end:]
s=s.replace(' seen=set()',' seen={f.name for f in (A/\'runtime/commands\').glob(\'*.json\')}')
(A/'runtime/native_controller_002.py').write_text(s,encoding='utf8')
prompt='''The coordinator stopped the old failing controller and reconnected this SAME author thread and SAME scoped Goal using the already installed complete Codex runtime 6257d9e8f63c0f2b, which includes codex-code-mode-host.exe. This is not a permission bypass: the previous failure was missing executable OS error 2, and no shared permissions, approval mode, sandbox, account, model or installation has changed. Recheck ordinary file execution once; preserve any new actual denial and do not loop on it. Existing old failures remain saved.

Your initial task remains intact below. Prior turns reported no mandatory input read and no mathematical progress; do not inherit invented progress. Execute the actual mathematical task now, write results, and maintain exact read scope. No duplicate author or old Goal resume.\n\n'''+(A/'prompts/AUTHOR_001.md').read_text(encoding='utf8')
(A/'prompts/AUTHOR_002_RUNTIME_REPAIR.md').write_text(prompt,encoding='utf8')
record={'activation_id':K['activation_id'],'failure':'Old runtime missing codex-code-mode-host.exe, OS error 2','old_controller_exit':json.loads((C/'EXIT.json').read_bytes()),'new_runtime':'C:/Users/dell/AppData/Local/OpenAI/Codex/bin/6257d9e8f63c0f2b/codex.exe','reinstalled':False,'shared_configuration_changed':False,'permissions_changed':False,'same_goal':K['goal_id'],'same_author':K['author_thread'],'no_new_activation':True,'script_sha256':hashlib.sha256(s.encode()).hexdigest()}
(A/'coordinator/EXECUTION_RUNTIME_REPAIR_002.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps(record))
