from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,hashlib,os
B=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01')
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_TERMINAL_PROMPT='0');rows=[]
for name,path in [('Rethlas','C:/Users/dell/src/Rethlas'),('Horizon','C:/Users/dell/src/Archon-Horizon')]:
 def git(*a):
  r=subprocess.run(['git','-c','core.fsmonitor=false','-C',path,*a],env=env,capture_output=True,timeout=60);return r
 head=git('rev-parse','HEAD');branch=git('branch','--show-current');dirty=git('status','--porcelain=v1','-z');remote=git('ls-remote','origin','HEAD')
 assert head.returncode==0 and branch.returncode==0 and dirty.returncode==0
 up=remote.stdout.decode().split()[0] if remote.returncode==0 and remote.stdout.split() else 'UNKNOWN'
 rows.append({'component':name,'path':path,'local_head':head.stdout.decode().strip(),'branch':branch.stdout.decode().strip(),'dirty':bool(dirty.stdout),'dirty_entry_count':len([x for x in dirty.stdout.split(b'\0') if x]),'dirty_status_sha256':hashlib.sha256(dirty.stdout).hexdigest(),'upstream_HEAD_observed':up,'upstream_read_exit':remote.returncode,'local_matches_upstream':up==head.stdout.decode().strip(),'local_modifications_preserved':True,'install_upgrade_pull_reset':False})
rec={'observed_utc':datetime.now(timezone.utc).isoformat(),'components':rows,'model_role_requests':'gpt-6-astra/ultra; actual native resume/start and authored spawn receipts bound separately','backend_identity':'UNKNOWN','verifier':'Historical denied service not retried; actual current submission status recorded separately','Horizon_doctor':'NOT_RUN; Horizon/Lean not used in this RETHLAS_ONLY stage, no model/environment test','Lean_version':'NOT_QUERIED','mathlib_revision':'NOT_QUERIED','shared_configuration_changes':0,'service_restarts':0,'not_a_latest_installation_claim':True}
f=B/'runtime/RH_READ_ONLY_VERSION_OBSERVATION.json';assert not f.exists();f.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(rec,ensure_ascii=False,indent=2))