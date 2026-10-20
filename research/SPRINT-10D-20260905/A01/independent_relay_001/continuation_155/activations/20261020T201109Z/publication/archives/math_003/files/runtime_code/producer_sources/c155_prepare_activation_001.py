from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,importlib.util,json,shutil

A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
OLD=A.parents[2]/'continuation_154/activations/20261020T180002Z'
I=A/'inputs';R=A/'runtime';N=A/'native/generation';P=A/'publication'
boot=json.loads((A/'FIRST_CONSUMPTION.json').read_bytes())
check=json.loads((I/'INPUT_READBACK.json').read_bytes())
assert not check['author_C155_or_successor_refs']
assert not (A/'RUN_CONTRACT.json').exists()
assert json.loads((OLD/'RUN_CONTRACT.json').read_bytes())['status']=='TERMINAL_CHECKPOINT'
for p in (N,P,A/'coordinator',R/'commands',R/'producer_sources'):p.mkdir(parents=True,exist_ok=False)
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
installed=Path('C:/Users/dell/src/Rethlas/agents/generation')
copied=[]
for name in ('AGENTS.md','.codex','.agents','mcp'):
    src=installed/name;dst=N/name
    if src.is_dir():shutil.copytree(src,dst,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    elif src.is_file():shutil.copyfile(src,dst)
for p in N.rglob('*'):
    if p.is_file():
        original=installed/p.relative_to(N);assert p.read_bytes()==original.read_bytes()
        copied.append({'path':p.relative_to(N).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())})
refs=N/'data/c155.refs';refs.mkdir(parents=True)
shutil.copytree(I,refs/'fixed_input')
shutil.copyfile(I/'TASK.md',N/'data/c155.md')
(N/'results/c155').mkdir(parents=True)
spec=importlib.util.spec_from_file_location('archive_read_channel',OLD/'publication/archive_nonmodel_002.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OP=R/'source_get_logs';m.OP.mkdir();m.WRITE=False
cache={}
for directory in (OLD/'publication/snapshots',OLD/'native/generation/data/c154.refs',
                  A.parents[2]/'continuation_153/activations/20261020T161647Z/publication/snapshots'):
    for p in m.longpath(directory).rglob('*'):
        if p.is_file() and p.stat().st_size<2_000_000:
            raw=p.read_bytes();cache.setdefault(sha(raw),p)
restored=[]
for e in json.loads((I/'SOURCE_BINDINGS.json').read_bytes())['objects']:
    local=cache.get(e['sha256'])
    raw=local.read_bytes() if local else m.api('contents/'+e['path']+'?ref='+e['commit'],raw=True)
    assert len(raw)==e['bytes'] and sha(raw)==e['sha256'] and m.blob(raw)==e['git_blob_sha1'],e['id']
    dst=refs/(e['id']+Path(e['path']).suffix);dst.write_bytes(raw)
    restored.append({**e,'local':dst.relative_to(N).as_posix(),'restored_exact':True,'retrieval':'immutable hash-bound local bytes' if local else 'immutable remote raw bytes','reading_status':'RESTORED; actual mathematical reading recorded separately'})
save(refs/'FIXED_SOURCE_MAP.json',restored);save(R/'SOURCE_RESTORE.json',restored)
t0=datetime.fromisoformat(boot['first_local_consumption_utc'])
contract={'task':'C155','run_id':boot['activation_id'],'activation_id':boot['activation_id'],
 'T0_utc':t0.isoformat(),'hard_end_utc':(t0+timedelta(hours=10)).isoformat(),
 'freeze_priority_utc':(t0+timedelta(hours=8)).isoformat(),'closeout_utc':(t0+timedelta(hours=9.5)).isoformat(),
 'research_cutoff_utc':(t0+timedelta(hours=9.5)).isoformat(),'fresh_latest_start_utc':(t0+timedelta(hours=8.5)).isoformat(),
 'old_topology_goal':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','native_workspace':str(N),'output':str(N/'results/c155'),
 'max_active_model_roles_recursive':3,'max_native_verification_inflight':1,'mathematical_checkpoints_seconds':[5400,10800,21600,28800],
 'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority','backend_attestation':'UNKNOWN',
 'quota_stop_remaining_percent':5,'native_verifier_timeout_seconds':3600,
 'device':'A current authorized native entry','device_B':'No Device B callable native endpoint observed in current enabled interfaces; no deployment/configuration attempted.',
 'branch':'author/rethlas-c155-correlated-moments-20261021','base':'246540bd7b3d800248c9e97449c3616274c6b132',
 'RH_MODE':'RETHLAS_ONLY','HISTORY_VISIBILITY':'V2_FULL_HISTORY','status':'PREPARED_CAPABILITY_GATE_REQUIRED',
 'old_goal_readonly':True,'no_next_round':True,'no_model_dispatched':True}
save(A/'RUN_CONTRACT.json',contract)
save(R/'ROLE_REGISTRY.json',{'activation_id':contract['run_id'],'hard_end_utc':contract['hard_end_utc'],'native_verifications_inflight':0,'roles':[]})
for name in ('hard_stop_watchdog.py','deadline_archive_001.py'):
    text=(OLD/'runtime'/name).read_text(encoding='utf8').replace('C154','C155').replace('c154','c155').replace('20261020T180002Z','20261020T201109Z')
    compile(text,name,'exec');(R/name).write_text(text,encoding='utf8',newline='\n')
text=(OLD/'publication/archive_nonmodel_002.py').read_text(encoding='utf8')
text=text.replace('C154','C155').replace('c154','c155').replace('20261020T180002Z','20261020T201109Z')
text=text.replace('75d65f31604dbba429741c391a7322c8f797fc42',contract['base'])
text=text.replace('author/rethlas-c155-middle-frequency-source-20261021',contract['branch'])
(P/'archive_nonmodel_002.py').write_text(text,encoding='utf8',newline='\n')
text=(OLD/'runtime/native_controller_001.py').read_text(encoding='utf8').replace('C154','C155').replace('c154','c155').replace('20261020T180002Z','20261020T201109Z')
text=text.replace('pending_elicitations={}','pending_elicitations={};pending_approvals={}')
old="  elif 'requestApproval' in method:\n   send({'id':v['id'],'result':{'decision':'decline'}})"
new="""  elif 'requestApproval' in method:
   # Preserve the actual request for scoped coordinator inspection; no blanket decline or approval.
   safe={k:x.get(k) for k in ('threadId','turnId','itemId','reason','command','cwd','availableDecisions')}
   save('APPROVAL_'+str(v['id'])+'.json',{'at':now(),'method':method,'id':v['id'],'request':safe})
   pending_approvals[v['id']]=safe"""
assert old in text;text=text.replace(old,new)
needle="  if (R/'runtime/STOP_NOW.json').exists():stop_owned('NONMODEL_STOP_GATE');break"
replacement="""  for request_id,req in list(pending_approvals.items()):
   response_file=C/('APPROVAL_RESPONSE_'+str(request_id)+'.json')
   if response_file.is_file():
    response=json.loads(response_file.read_bytes())
    assert req.get('threadId')==tid
    assert response.get('decision') in ('accept','decline','cancel')
    send({'id':request_id,'result':response})
    log('APPROVAL_RESPONSES.jsonl',{'at':now(),'id':request_id,'response':response,'source':'explicit scoped coordinator disposition; not a claimed human decision'})
    del pending_approvals[request_id]
"""+needle
assert needle in text;text=text.replace(needle,replacement)
compile(text,'native_controller_001.py','exec');(R/'native_controller_001.py').write_text(text,encoding='utf8',newline='\n')
save(R/'PREPARE_BINDING.json',{'at':now(),'source_objects':len(restored),'native_copied_files':copied,'shared_config_changed':False,'new_native_thread_not_resume':True,'T0_never_reset':True,'approval_protocol':'pending actual request; per-request scoped disposition','provider_backend':'UNKNOWN'})
save(R/'STACK_SAFE_SUMMARY.json',{'at':now(),'Rethlas_local':'887cc46427636bbdd235160a112f9a30ae81d040','Rethlas_upstream':'e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7','Rethlas_dirty_lines':46,'Horizon_local':'c8885e05f1d0dff40f727ec45d5238b3c80b6336','Horizon_upstream':'50989563c6577356cd6fd5c916270d8a031fc2fb','Horizon_dirty_lines':0,'source':'Actual read-only git outputs this activation','shared_code_changed':False,'Horizon_doctor':'Not retried: prior execution-policy refusal preserved in C154; no bypass. Default RETHLAS_ONLY.','Lean_version':'UNKNOWN','mathlib_revision':'UNKNOWN'})
print(json.dumps({'activation':str(A),'restored':len(restored),'T0':contract['T0_utc'],'hard_end':contract['hard_end_utc'],'models_started':0}))
