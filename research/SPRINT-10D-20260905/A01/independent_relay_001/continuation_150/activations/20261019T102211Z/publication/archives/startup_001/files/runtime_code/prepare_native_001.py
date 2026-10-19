from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util,base64,concurrent.futures,shutil,subprocess,urllib.request,re,os
A=Path(__file__).resolve().parents[1];R=A.parents[2];old=R/'continuation_149/activations/20261019T054305Z';N=A/'native/generation'
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
sha=lambda b:hashlib.sha256(b).hexdigest()
files={p.name:p for p in (A/'inputs').iterdir() if p.is_file()}
checks=[]
for ln in files['CHECKSUMS.sha256'].read_text().splitlines():
 if not ln.strip():continue
 h,name=ln.split(None,1);name=name.strip().lstrip('*')
 p=files[name];b=p.read_bytes();assert sha(b)==h
 checks.append({'file':name,'sha256':h,'bytes':len(b),'equal':True})
save(A/'runtime/CHECKSUM_VERIFICATION.json',{'all_equal':True,'checks':checks})
sp=importlib.util.spec_from_file_location('old_archive',old/'publication/archive_nonmodel_001.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);m.OP=A/'runtime';m.WRITE=False;m.channel()
j=json.loads(files['SOURCE_BINDINGS.json'].read_bytes());rows=j['sources'] if 'sources' in j else j['files']
dest=N/'data/c150.refs';dest.mkdir(parents=True,exist_ok=True)
def get(e):
 name=re.sub(r'[^A-Za-z0-9_.-]+','_',e['id']);path=dest/name
 b=m.api('contents/'+e['path']+'?ref='+e['ref'],raw=True)
 assert len(b)==e['bytes'] and sha(b)==e['sha256']
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==e['git_blob_sha1']
 path.write_bytes(b)
 return {'id':e['id'],'local':str(path.relative_to(N)).replace('\\','/'),'ref':e['ref'],'remote_path':e['path'],'bytes':len(b),'sha256':sha(b),'git_blob_sha1':e['git_blob_sha1'],'restored_exact':True,'read_scope':'RESTORED_NOT_YET_AUTHOR_READ'}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:restored=list(pool.map(get,rows))
save(dest/'FIXED_SOURCE_MAP.json',restored);save(A/'runtime/SOURCE_RESTORE.json',restored)
for name in ['AGENTS.md','.codex','.agents']:
 s=Path('C:/Users/dell/src/Rethlas/agents/generation')/name
 if s.is_dir():shutil.copytree(s,N/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 elif s.is_file():shutil.copyfile(s,N/name)
shutil.copytree(A/'inputs',dest/'fixed_input')
shutil.copyfile(A/'inputs/TASK.md',N/'data/c150.md')
for name in ['hard_stop_watchdog.py','deadline_archive_001.py','native_review_owned.py','native_controller_002.py']:
 s=(old/'runtime'/name).read_text(encoding='utf8').replace('C149','C150').replace('c149','c150').replace('20261019T054305Z','20261019T102211Z')
 if name=='native_controller_002.py':
  s=s.replace("def save(n,v):(C/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\\n',encoding='utf-8')","def atomic(p,v):\n t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\\n',encoding='utf8');os.replace(t,p)\ndef save(n,v):atomic(C/n,v)")
  s=s.replace("(R/'RUN_CONTRACT.json').write_text(json.dumps(K,indent=2)+'\\n',encoding='utf8')","atomic(R/'RUN_CONTRACT.json',K)")
  s=s.replace("(R/'runtime/ROLE_REGISTRY.json').write_text(json.dumps(registry,indent=2)+'\\n',encoding='utf8')","atomic(R/'runtime/ROLE_REGISTRY.json',registry)")
  s=s.replace("regpath.write_text(json.dumps(reg,indent=2)+'\\n',encoding='utf8')","atomic(regpath,reg)")
  s=s.replace("'reasoningEffort')","'reasoningEffort')")
 (A/'runtime'/name).write_text(s,encoding='utf8')
# Read-only health/version; no update or service launch.
st=[]
for repo in ['C:/Users/dell/src/Rethlas','C:/Users/dell/src/Archon-Horizon']:
 item={'repo':repo}
 for key,args in [('HEAD',['rev-parse','HEAD']),('branch',['branch','--show-current']),('remote',['remote','-v']),('status',['status','--short']),('upstream',['ls-remote','origin','HEAD'])]:
  try:
   r=subprocess.run(['git','-C',repo]+args,capture_output=True,text=True,encoding='utf8',timeout=30);item[key]={'returncode':r.returncode,'output':r.stdout,'error':r.stderr}
  except Exception as e:item[key]={'error':str(e)}
 st.append(item)
save(A/'runtime/STACK_IDENTITY.json',st)
for port in [8092]:
 try:
  with urllib.request.urlopen('http://127.0.0.1:'+str(port)+'/health',timeout=5) as f:v=json.load(f)
 except Exception as e:v={'status':'UNAVAILABLE','error_type':type(e).__name__,'error':str(e),'no_restart':True}
 save(A/'runtime/VERIFIER_HEALTH.json',v)
ps='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe'
r=subprocess.run([ps,'-NoProfile','-File','C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1','doctor'],capture_output=True,timeout=30)
(A/'runtime/HORIZON_DOCTOR.txt').write_bytes(r.stdout+r.stderr)
save(A/'runtime/HORIZON_DOCTOR_STATUS.json',{'returncode':r.returncode,'no_retry':True,'no_model_request':True})
save(A/'runtime/ROLE_REGISTRY.json',{'activation_id':'C150_20261019T102211Z','hard_end_utc':'2026-10-19T20:22:11Z','native_verifications_inflight':0,'roles':[]})
save(A/'INPUT_REGISTRATION.json',{'task_commit':'a8e56aba9356518b6cceb411b12ef19a9b3854e2','task_sha256':sha(files['TASK.md'].read_bytes()),'authorization_sha256':sha((A/'START_AUTHORIZATION.md').read_bytes()),'web_bytes_verified':True,'source_count':len(restored)})
(A/'runtime/commands').mkdir(exist_ok=True)
print(json.dumps({'sources':len(restored),'checks':len(checks),'native_workspace':str(N),'prepared':True},ensure_ascii=False))

