"""Publish an already frozen, stage-scoped progress directory and read every remote path.
No model, worker, Goal or stop operation. Does not edit the prepared mathematics.
"""
from pathlib import Path
import argparse,base64,concurrent.futures,datetime,hashlib,json,os,re,subprocess,urllib.parse
OPS=Path(__file__).resolve().parent
STAGE=json.loads((OPS/'stage.json').read_text())
REPO=Path(STAGE['worktree'])
BRANCH=STAGE['branch']
PARENT=Path(STAGE['archive_relative_path']).parent.as_posix()
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def git(*args):
 return subprocess.check_output(['git',*args],cwd=REPO).decode().strip()
def dump(path,obj): path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def checked_path(rel):
 if not re.fullmatch(re.escape(PARENT+'/'+STAGE['stage_id']+'/progress_')+r'[0-9]{8}T[0-9]{6}Z',rel):
  raise ValueError('Not an exact same-stage progress timestamp path')
 dest=REPO/rel
 assert dest.is_dir() and not dest.is_symlink()
 files=sorted(f for f in dest.rglob('*') if f.is_file())
 assert files and not any(f.is_symlink() for f in dest.rglob('*'))
 return dest,files
def authenticated_json(endpoint):
 # Retry only transient read failures; never change commit/path or relax byte checks.
 import time
 transient=('eof','connection reset','timed out','timeout','tls handshake','http 502','http 503','http 504','temporary failure')
 for attempt in range(4):
  try:
   proc=subprocess.run(['gh','api',endpoint],capture_output=True,text=True,timeout=45)
   if proc.returncode==0:
    return json.loads(proc.stdout)
   exc=subprocess.CalledProcessError(proc.returncode,proc.args,output=proc.stdout,stderr=proc.stderr)
   retry=any(term in proc.stderr.lower() for term in transient)
  except subprocess.TimeoutExpired as error:
   exc=error;retry=True
  if not retry or attempt==3:raise exc
  time.sleep(2**attempt)

def readback(commit,rel,label):
 assert re.fullmatch(r'[a-f0-9]{40}',commit)
 dest,files=checked_path(rel)
 def one(f):
  path=f.relative_to(REPO).as_posix()
  endpoint='repos/ddd99-debug/single-far-field-root/contents/'+urllib.parse.quote(path,safe='/')+'?ref='+commit
  j=authenticated_json(endpoint)
  assert j['path']==path and j['type']=='file',path
  if j.get('encoding')=='base64':
   remote=base64.b64decode(j['content'])
   transport='contents-base64'
  elif j.get('encoding')=='none':
   # Contents API omits content above 1 MB; bind exact path/commit metadata
   # to its immutable Git blob, preserving every original byte comparison.
   bj=authenticated_json('repos/ddd99-debug/single-far-field-root/git/blobs/'+j['sha'])
   assert bj['sha']==j['sha'] and bj['encoding']=='base64',path
   remote=base64.b64decode(bj['content'])
   assert len(remote)==bj['size'],path
   transport='contents-path-plus-git-blob'
  else:
   raise AssertionError('Unsupported GitHub encoding for '+path)
  local=f.read_bytes()
  assert len(remote)==j['size'] and remote==local,path
  blob=hashlib.sha1(b'blob '+str(len(remote)).encode()+b'\0'+remote).hexdigest()
  assert blob==j['sha'],path
  return {'path':path,'bytes':len(remote),'sha256':hashlib.sha256(remote).hexdigest(),'git_blob_sha1':blob,'path_bound':True,'remote_bytes_equal':True,'transport':transport}
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex: rows=list(ex.map(one,files))
 receipt={'at_utc':now(),'payload_commit':commit,'archive_relative_path':rel,'method':'Fresh authenticated GitHub Contents API per exact commit/path; content above 1 MB fetched by its bound immutable Git blob; original bytes, size, Git blob/path binding and SHA256 compared.','all_paths_readback':True,'files_count':len(rows),'files':rows}
 dump(OPS/(label+'.json'),receipt)
 return receipt
def _publish_unlocked(rel,message,label):
 dest,files=checked_path(rel)
 assert git('branch','--show-current')==BRANCH
 assert not git('diff','--cached','--name-only')
 assert not git('diff','--name-only')
 assert not git('ls-tree','--name-only','HEAD','--',rel),'Refusing to modify a previously committed snapshot'
 patterns=[rb'\bsk-[A-Za-z0-9_-]{24,}',rb'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})',rb'\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b',rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']
 for f in files:
  assert f.name.lower() not in {'auth.json','.env','credentials.json'}
  assert not any(re.search(pattern,f.read_bytes()) for pattern in patterns),'Potential secret pattern in '+f.relative_to(dest).as_posix()
 probe=subprocess.run(['git','ls-remote','--exit-code','origin','refs/heads/'+BRANCH],cwd=REPO,capture_output=True,text=True)
 if probe.returncode==2:
  assert git('rev-parse','HEAD')==STAGE['base_research_commit'],'Unexpected new-branch base'
  remote=local=git('rev-parse','HEAD')
 else:
  assert probe.returncode==0,probe.stderr
  subprocess.run(['git','fetch','--quiet','origin','refs/heads/'+BRANCH],cwd=REPO,check=True)
  remote=git('rev-parse','FETCH_HEAD');local=git('rev-parse','HEAD')
 assert remote==local,'Independent research branch moved; inspect explicitly. No merge or force push is authorized.'
 subprocess.run(['git','add','--force','--sparse','--',rel],cwd=REPO,check=True)
 changed=git('diff','--cached','--name-only').splitlines()
 assert len(changed)==len(files) and all(p.startswith(rel+'/') for p in changed)
 subprocess.run(['git','commit','-m',message],cwd=REPO,check=True,stdout=subprocess.DEVNULL)
 commit=git('rev-parse','HEAD')
 pending={'at_utc':now(),'payload_commit':commit,'branch':BRANCH,'archive_relative_path':rel,'status':'COMMITTED_REMOTE_READBACK_PENDING'}
 dump(OPS/(label+'_COMMIT.json'),pending)
 subprocess.run(['git','push','origin','HEAD:refs/heads/'+BRANCH],cwd=REPO,check=True)
 receipt=readback(commit,rel,label+'_REMOTE_READBACK')
 registry=json.loads((OPS/'PUBLISHED_SNAPSHOTS.json').read_text())
 assert registry['stage_id']==STAGE['stage_id'] and registry['branch']==BRANCH
 assert not any(x['archive_relative_path']==rel for x in registry['snapshots'])
 registry['snapshots'].append({'payload_commit':commit,'branch':BRANCH,'archive_relative_path':rel,'files':len(files),'all_paths_readback':True,'readback_receipt':label+'_REMOTE_READBACK.json'})
 dump(OPS/'PUBLISHED_SNAPSHOTS.json',registry)
 return {k:v for k,v in receipt.items() if k!='files'}
def publish(rel,message,label):
 import fcntl
 with (OPS/'publication-serialization.lock').open('a') as guard:
  fcntl.flock(guard,fcntl.LOCK_EX)
  return _publish_unlocked(rel,message,label)

if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('action',choices=['publish','readback'])
 ap.add_argument('--relative',required=True)
 ap.add_argument('--label',required=True)
 ap.add_argument('--message')
 ap.add_argument('--commit')
 args=ap.parse_args()
 assert re.fullmatch(r'[A-Za-z0-9_-]+',args.label)
 lock=OPS/'progress-publication.lock'
 fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
 try:
  os.write(fd,str(os.getpid()).encode());os.close(fd)
  result=publish(args.relative,args.message,args.label) if args.action=='publish' else readback(args.commit,args.relative,args.label)
  print(json.dumps({k:v for k,v in result.items() if k!='files'},ensure_ascii=False))
 finally:
  lock.unlink()
