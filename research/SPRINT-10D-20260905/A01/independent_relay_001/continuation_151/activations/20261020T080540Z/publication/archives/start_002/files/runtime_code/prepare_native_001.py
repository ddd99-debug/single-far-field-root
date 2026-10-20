from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, importlib.util, base64, concurrent.futures, shutil, subprocess, urllib.request, os
A=Path(__file__).resolve().parents[1];R=A.parents[2]
old=R/'continuation_150/activations/20261019T102211Z';N=A/'native/generation'
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
sha=lambda b:hashlib.sha256(b).hexdigest()
spec=importlib.util.spec_from_file_location('c150_archive_channel',old/'publication/archive_nonmodel_001.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.OP=A/'runtime';m.WRITE=False;m.channel()
ref='cf6cc682a69195e2205e2e7ee0ee09fa6e88f6b1';folder='prompts/RETHLAS_C151_INNER_DISK_CAUCHY_20261019'
save(A/'runtime/BOOTSTRAP_RECONCILIATION.json',{'at':datetime.now(timezone.utc).isoformat(),'failure':'first reader expected files only; fixed task has coordinator_audits directory','mathematical_rejection':False,'remote_mutations':False,'clock_preserved':True})
records=[]
def fetchdir(remote,local):
 for e in m.api('contents/'+remote+'?ref='+ref):
  if e['type']=='dir':fetchdir(e['path'],local/e['name']);continue
  assert e['type']=='file'
  p=local/e['name'];p.parent.mkdir(parents=True,exist_ok=True)
  if p.exists():
   b=p.read_bytes()
   assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==e['sha']
  else:
   j=m.api('git/blobs/'+e['sha']);b=base64.b64decode(j['content'])
   assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==e['sha'];p.write_bytes(b)
  records.append({'path':e['path'],'local':str(p.relative_to(A)),'bytes':len(b),'sha256':sha(b),'git_blob_sha1':e['sha']})
fetchdir(folder,A/'inputs')
save(A/'runtime/INPUT_READBACK.json',{'commit':ref,'files':records,'all_git_blobs_equal':True})
checks=[]
for ln in (A/'inputs/CHECKSUMS.sha256').read_text().splitlines():
 if not ln.strip():continue
 h,name=ln.split(None,1);name=name.strip().lstrip('*');b=(A/'inputs'/name).read_bytes();assert sha(b)==h
 checks.append({'path':name,'sha256':h,'bytes':len(b),'equal':True})
save(A/'runtime/CHECKSUM_VERIFICATION.json',{'all_equal':True,'checks':checks})
coll={p:m.api('git/matching-refs/heads/'+p) for p in ['author/rethlas-c151','author/rethlas-c152']}
save(A/'runtime/REMOTE_COLLISION_CHECK.json',{'at':datetime.now(timezone.utc).isoformat(),'matching_refs':coll})
assert all(not v for v in coll.values()),'Existing C151/successor branch: reconcile'
receipt=m.api('git/commits/af05cc64474ebc4e0a525ae85db6e1d1f601ebb9')
save(A/'runtime/TASK_PUBLICATION_RECEIPT_IDENTITY.json',{'commit':receipt['sha'],'tree':receipt['tree']['sha'],'parents':[p['sha'] for p in receipt['parents']]})
rows=json.loads((A/'inputs/SOURCE_BINDINGS.json').read_bytes())['sources']
dest=N/'data/c151.refs';dest.mkdir(parents=True,exist_ok=True)
def get(e):
 p=dest/e['id'];b=m.api('contents/'+e['path']+'?ref='+e['ref'],raw=True)
 assert len(b)==e['bytes'] and sha(b)==e['sha256']
 blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
 assert blob==e['git_blob_sha']
 p.write_bytes(b)
 return {'id':e['id'],'label':e.get('label'),'local':str(p.relative_to(N)).replace('\\','/'),'ref':e['ref'],'remote_path':e['path'],'bytes':len(b),'sha256':sha(b),'git_blob_sha1':blob,'restored_exact':True,'read_scope':'RESTORED_NOT_YET_READ'}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:restored=list(pool.map(get,rows))
save(dest/'FIXED_SOURCE_MAP.json',restored);save(A/'runtime/SOURCE_RESTORE.json',restored)
for name in ['AGENTS.md','.codex','.agents']:
 s=Path('C:/Users/dell/src/Rethlas/agents/generation')/name
 if s.is_dir():shutil.copytree(s,N/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 elif s.is_file():shutil.copyfile(s,N/name)
shutil.copytree(A/'inputs',dest/'fixed_input')
shutil.copyfile(A/'START_AUTHORIZATION.md',dest/'START_AUTHORIZATION.md')
shutil.copyfile(A/'inputs/TASK.md',N/'data/c151.md')
for name in ['hard_stop_watchdog.py','deadline_archive_001.py','native_review_owned.py','native_controller_002.py']:
 s=(old/'runtime'/name).read_text(encoding='utf8').replace('C150','C151').replace('c150','c151').replace('20261019T102211Z','20261020T080540Z')
 (A/'runtime'/name).write_text(s,encoding='utf8');compile(s,str(A/'runtime'/name),'exec')
# User says old Goal read-only even if it is not paused: do not alter state for display.
p=A/'runtime/native_controller_002.py';s=p.read_text(encoding='utf8').replace(";assert g.get('status')=='paused'","")
p.write_text(s,encoding='utf8')
st=[]
for repo in ['C:/Users/dell/src/Rethlas','C:/Users/dell/src/Archon-Horizon']:
 item={'repo':repo}
 for key,args in [('HEAD',['rev-parse','HEAD']),('branch',['branch','--show-current']),('remote',['remote','-v']),('status',['status','--short']),('upstream',['ls-remote','origin','HEAD'])]:
  try:
   z=subprocess.run(['git','-C',repo]+args,capture_output=True,text=True,encoding='utf8',timeout=30);item[key]={'returncode':z.returncode,'output':z.stdout,'error':z.stderr}
  except Exception as e:item[key]={'error':str(e)}
 st.append(item)
save(A/'runtime/STACK_IDENTITY.json',st)
try:
 with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=5) as f:v=json.load(f)
except Exception as e:v={'status':'UNAVAILABLE','error_type':type(e).__name__,'error':str(e),'no_restart':True}
save(A/'runtime/VERIFIER_HEALTH.json',v)
ps='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe'
z=subprocess.run([ps,'-NoProfile','-File','C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1','doctor'],capture_output=True,timeout=30)
(A/'runtime/HORIZON_DOCTOR.txt').write_bytes(z.stdout+z.stderr)
save(A/'runtime/HORIZON_DOCTOR_STATUS.json',{'returncode':z.returncode,'no_retry':True,'no_model_request':True})
K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
save(A/'runtime/ROLE_REGISTRY.json',{'activation_id':K['run_id'],'hard_end_utc':K['hard_end_utc'],'native_verifications_inflight':0,'roles':[]})
save(A/'INPUT_REGISTRATION.json',{'task_commit':ref,'task_sha256':sha((A/'inputs/TASK.md').read_bytes()),'authorization_sha256':sha((A/'START_AUTHORIZATION.md').read_bytes()),'web_bytes_verified':True,'source_count':len(restored)})
(A/'runtime/commands').mkdir(exist_ok=True)
print(json.dumps({'sources':len(restored),'checks':len(checks),'native_workspace':str(N),'prepared':True},ensure_ascii=False))
