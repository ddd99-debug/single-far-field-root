from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,importlib.util,json,shutil,subprocess
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z')
OLD=A.parents[2]/'continuation_155/activations/20261020T201109Z'
I=A/'inputs';R=A/'runtime';N=A/'native/generation';P=A/'publication'
boot=json.loads((A/'FIRST_CONSUMPTION.json').read_bytes())
check=json.loads((I/'INPUT_READBACK.json').read_bytes())
assert not check['author_C156_or_successor_refs']
assert json.loads((OLD/'RUN_CONTRACT.json').read_bytes())['status']=='TERMINAL_CHECKPOINT'
assert not (A/'RUN_CONTRACT.json').exists()
for p in (N,P,A/'coordinator',R/'commands',R/'producer_sources'):p.mkdir(parents=True,exist_ok=False)
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
installed=Path('C:/Users/dell/src/Rethlas/agents/generation')
copied=[]
for name in ('AGENTS.md','.codex','.agents','mcp'):
    src=installed/name;dst=N/name
    if src.is_dir():shutil.copytree(src,dst,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    elif src.is_file():shutil.copyfile(src,dst)
for p in N.rglob('*'):
    if p.is_file():
        assert p.read_bytes()==(installed/p.relative_to(N)).read_bytes()
        copied.append({'path':p.relative_to(N).as_posix(),'sha256':sha(p.read_bytes())})
refs=N/'data/c156.refs';refs.mkdir(parents=True)
shutil.copytree(I,refs/'fixed_input');shutil.copyfile(I/'TASK.md',N/'data/c156.md')
(N/'results/c156').mkdir(parents=True)
spec=importlib.util.spec_from_file_location('source_channel',OLD/'publication/archive_nonmodel_002.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.OP=R/'source_get_logs';m.OP.mkdir();m.WRITE=False
restored=[]
repo=A.parents[6]
assert repo.name=='publication',str(repo)
for e in json.loads((I/'SOURCE_BINDINGS.json').read_bytes())['objects']:
    rel=e['path'];local=repo/rel
    if '/publication/archives/' in rel:
        left,right=rel.split('/publication/archives/',1);label,tail=right.split('/',1)
        local=repo/left/'publication/snapshots'/label/'payload'/tail
    raw=local.read_bytes() if local.is_file() else m.api('contents/'+rel+'?ref='+e['commit'],raw=True)
    assert len(raw)==e['bytes'] and sha(raw)==e['sha256'] and m.blob(raw)==e['git_blob_sha1'],e['id']
    dst=refs/(e['id']+Path(rel).suffix);dst.write_bytes(raw)
    restored.append({**e,'local':dst.relative_to(N).as_posix(),'restored_exact':True,'retrieval':'hash-bound local immutable bytes' if local.is_file() else 'remote immutable raw bytes','reading_status':'RESTORED, mathematical reading separately recorded'})
save(refs/'FIXED_SOURCE_MAP.json',restored);save(R/'SOURCE_RESTORE.json',restored)
t0=datetime.fromisoformat(boot['first_local_consumption_utc'])
contract={'task':'C156','run_id':boot['activation_id'],'activation_id':boot['activation_id'],
 'T0_utc':t0.isoformat(),'hard_end_utc':(t0+timedelta(hours=10)).isoformat(),
 'freeze_priority_utc':(t0+timedelta(hours=8)).isoformat(),'closeout_utc':(t0+timedelta(hours=9.5)).isoformat(),
 'research_cutoff_utc':(t0+timedelta(hours=8)).isoformat(),'fresh_latest_start_utc':(t0+timedelta(hours=8.5)).isoformat(),
 'old_topology_goal':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','native_workspace':str(N),'output':str(N/'results/c156'),
 'max_active_model_roles_recursive':3,'max_native_verification_inflight':1,'mathematical_checkpoints_seconds':[3600,10800,25200,28800],
 'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority','backend_attestation':'UNKNOWN',
 'quota_stop_remaining_percent':5,'native_verifier_timeout_seconds':3600,
 'device':'A existing native entry','device_B':'No callable B endpoint observed; no new deployment or permission change.',
 'branch':'author/rethlas-c156-resonant-source-defect-20261021','base':'75ab0698ed08649028871ff52dc631122a967397',
 'RH_MODE':'RETHLAS_ONLY','HISTORY_VISIBILITY':'V2_FULL_HISTORY','status':'PREPARED_CAPABILITY_GATE_REQUIRED',
 'old_goal_readonly':True,'no_next_round':True,'no_model_dispatched':True}
save(A/'RUN_CONTRACT.json',contract)
save(R/'ROLE_REGISTRY.json',{'activation_id':contract['run_id'],'hard_end_utc':contract['hard_end_utc'],'native_verifications_inflight':0,'roles':[]})
for name in ('hard_stop_watchdog.py','deadline_archive_001.py','native_controller_001.py'):
    s=(OLD/'runtime'/name).read_text(encoding='utf-8').replace('C155','C156').replace('c155','c156').replace('continuation_155','continuation_156').replace('20261020T201109Z','20261021T012247Z')
    compile(s,name,'exec');(R/name).write_text(s,encoding='utf-8',newline='\n')
s=(OLD/'publication/archive_nonmodel_002.py').read_text(encoding='utf-8')
s=s.replace('C155','C156').replace('c155','c156').replace('continuation_155','continuation_156').replace('20261020T201109Z','20261021T012247Z')
s=s.replace("BASE = '246540bd7b3d800248c9e97449c3616274c6b132'","BASE = '"+contract['base']+"'")
s=s.replace('author/rethlas-c156-correlated-moments-20261021',contract['branch'])
compile(s,'archive_nonmodel_002.py','exec');(P/'archive_nonmodel_002.py').write_text(s,encoding='utf-8',newline='\n')
save(R/'PREPARE_BINDING.json',{'at':now(),'source_objects':len(restored),'native_files':copied,'shared_config_changed':False,'new_thread_not_resume':True,'T0_never_reset':True,'provider_backend':'UNKNOWN'})
stack=[]
for label,root in [('Rethlas','C:/Users/dell/src/Rethlas'),('Horizon','C:/Users/dell/src/Archon-Horizon')]:
    values={}
    for key,args in [('head',['rev-parse','HEAD']),('branch',['branch','--show-current']),('dirty',['status','--porcelain']),('upstream',['ls-remote','origin','HEAD'])]:
        r=subprocess.run(['git','-C',root]+args,capture_output=True,text=True,encoding='utf-8',timeout=30)
        values[key]={'exit_code':r.returncode,'value':r.stdout if key!='dirty' else {'lines':len(r.stdout.splitlines()),'sha256':sha(r.stdout.encode())}}
    stack.append({'name':label,'values':values})
save(R/'STACK_SAFE_SUMMARY.json',{'at':now(),'read_only_git':stack,'shared_code_changed':False,'Horizon_doctor':'No new invocation: prior genuine refusal is retained; RETHLAS_ONLY and no mature formalization target.','Lean_version':'UNKNOWN','mathlib_revision':'UNKNOWN'})
print(json.dumps({'at':now(),'restored_objects':len(restored),'T0':contract['T0_utc'],'hard_end':contract['hard_end_utc'],'models_started':0}))
