"""Recover the immutable checkpoint after RemoteDisconnected during blob POST.
Content addressed GET precedes any repeated blob write. No permission retries.
No shared source/config edits, no Git checkout mutation, no force update.
"""
from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json,hashlib,base64,os,urllib.parse
here=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('c158_immutable_archive',here/'archive_c158_001.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
P=m.P;label='mathematical_checkpoint_010';dest=P/'snapshots'/label
failure=P/'PUBLICATION_TRANSPORT_FAILURE_011.json'
if not failure.exists():m.save(failure,{'at':m.now(),'label':label,'action':'POST git/blobs','error':'http.client.RemoteDisconnected: Remote end closed connection without response','http_permission_rejection':False,'commit_created_by_failed_call':False,'evidence':'snapshots/mathematical_checkpoint_010/http/HTTP_LOG.jsonl','recovery':'Verify current own ref and content-addressed blobs; no time reset, no permission or configuration changes.'})
snap=m.load(dest/'SNAPSHOT.json');assert not(dest/'PUBLISHED.json').exists()
lock=P/'WRITER.lock';fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.write(fd,m.enc({'pid':os.getpid(),'at':m.now(),'activation':m.K['activation_id'],'label':label,'recovery':'011'}));os.close(fd)
try:
 m.ch.OP=dest/'http_recovery_011';m.ch.OP.mkdir(exist_ok=True);m.ch.WRITE=True
 main_before=m.remote_ref('main')['object']['sha'];pr_before=m.ch.api('pulls/91')['head']['sha']
 own=m.remote_ref(m.BRANCH);assert own
 parent=own['object']['sha'];assert parent==m.load(P/'LAST_PUBLICATION.json')['commit']
 c=m.ch.api('git/commits/'+parent);entries=[];ledger=[]
 for i,row in enumerate(snap['files']):
  b=m.stable(dest/'payload'/row['payload_path']);assert m.sha(b)==row['sha256'] and len(b)==row['bytes']
  m.check_public(b,row['payload_path']);h=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
  found=m.ch.api('git/blobs/'+h,missing=True)
  if found:
   assert found['sha']==h and found['size']==len(b)
   assert base64.b64decode(found['content'])==b
   action='REUSED_EXISTING_BLOB_RAW_EQUAL'
  else:
   made=m.ch.api('git/blobs',{'content':base64.b64encode(b).decode(),'encoding':'base64'})
   assert made['sha']==h;action='CREATED_MISSING_BLOB'
  assert row['path'].startswith(m.PREFIX+label+'/')
  entries.append({'path':row['path'],'mode':'100644','type':'blob','sha':h})
  ledger.append({'path':row['path'],'sha1':h,'sha256':row['sha256'],'action':action})
  m.save(dest/'BLOB_RECOVERY_011.json',{'at':m.now(),'rows':ledger})
  if (i+1)%20==0:print(json.dumps({'blob_progress':i+1,'total':len(snap['files'])}),flush=True)
 tree=m.ch.api('git/trees',{'base_tree':c['tree']['sha'],'tree':entries})
 made=m.ch.api('git/commits',{'message':'research: C158 private immutable '+label,'tree':tree['sha'],'parents':[parent]})
 assert m.remote_ref(m.BRANCH)['object']['sha']==parent
 m.ch.api('git/refs/heads/'+m.BRANCH,{'sha':made['sha'],'force':False},method='PATCH')
 assert m.remote_ref(m.BRANCH)['object']['sha']==made['sha']
 result={'at':m.now(),'activation_id':m.K['activation_id'],'commit':made['sha'],'parent':parent,'branch':m.BRANCH,'private_repository':True,'tree':tree['sha'],'new_paths':len(entries),'main_before':main_before,'main_after':m.remote_ref('main')['object']['sha'],'pr91_before':pr_before,'pr91_after':m.ch.api('pulls/91')['head']['sha'],'local_before':snap['local_before'],'local_after':m.repo_local(),'protected_write_requests':0,'transport_recovery':'011; content-addressed blob readback before retry'}
 assert result['local_before']==result['local_after']
 m.save(dest/'PUBLISHED.json',result);print(json.dumps(result),flush=True)
finally:
 if lock.exists():lock.unlink()
