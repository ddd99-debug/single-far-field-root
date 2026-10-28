"""W9 real-compensation single-writer append-only Git-data archive using the existing private channel.
Never edits a Git checkout/index, protected branch, Goal, or process.
snapshot -> publish -> raw readback. Explicit selection, stable hashes, no force.
"""
from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json,hashlib,base64,re,sys,os,subprocess,urllib.parse
def lp(p):
 s=str(Path(p).absolute());return Path(s if s.startswith('\\\\?\\')else'\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);REPO=lp(Path('G:/RH_A01_20260908_001/publication'));RELAY=REPO/'research/SPRINT-10D-20260905/A01/independent_relay_001'
P=A/'publication';K=json.loads((A/'RUN_CONTRACT.json').read_bytes());BRANCH=K['branch'];BASE=K['base'];PREFIX=A.relative_to(REPO).as_posix()+'/publication/archives/'
OLD=RELAY/'continuation_157/activations/20261021T031027Z/publication/archive_nonmodel_004.py'
s=importlib.util.spec_from_file_location('existing_private_publication_channel',OLD);ch=importlib.util.module_from_spec(s);s.loader.exec_module(ch);ch.BRANCH=BRANCH
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def enc(v):return(json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode()
def load(p):return json.loads(p.read_bytes())
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(enc(v))
def stable(p):
 b=p.read_bytes();assert p.read_bytes()==b,'Concurrent modification: '+str(p);return b
def check_public(b,name):
 assert not re.search(rb'(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----',b),'Credential pattern: '+name
 if name.endswith(('.md','.json','.jsonl','.txt','.log')):
  assert not re.search(rb'"(?:access_token|refresh_token|encrypted_content|reasoning_content|systemInstructions|developerInstructions)"\s*:',b),'Excluded private field: '+name
def repo_local():
 root=str(REPO).removeprefix('\\\\?\\')
 def g(*args):return subprocess.check_output(['git','-C',root,*args],text=True,encoding='utf8').strip()
 idx=REPO/'.git/index'
 return{'branch':g('branch','--show-current'),'head':g('rev-parse','HEAD'),'index_sha256':sha(idx.read_bytes())if idx.is_file()else None}
def remote_ref(ref):
 return ch.api('git/ref/heads/'+urllib.parse.quote(ref,safe='/'),missing=True)
def snapshot(label):
 assert re.fullmatch(r'[a-z0-9_]+',label)
 dest=P/'snapshots'/label;assert not dest.exists(),'Immutable snapshot already exists'
 payload=dest/'payload';payload.mkdir(parents=True)
 selection=load(P/'PUBLISH_SELECTION.json');previous=load(P/'LAST_PUBLICATION.json')if(P/'LAST_PUBLICATION.json').exists()else{}
 mapping=previous.get('logical_mapping',{});rows=[]
 for item in selection['files']:
  rel=item['source'];name=item['logical'];assert not Path(rel).is_absolute()and'..'not in Path(rel).parts
  src=A/rel;blob=stable(src);check_public(blob,name);h=sha(blob)
  prev=mapping.get(name)
  if prev and prev['sha256']==h:
   rows.append({'logical_path':name,'bytes':len(blob),'sha256':h,'reuse':{'commit':prev['commit'],'path':prev['path']}})
  else:
   target='files/'+name;out=payload/target;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(blob)
   rows.append({'logical_path':name,'bytes':len(blob),'sha256':h,'new_archive_path':target})
 manifest={'activation_id':K['activation_id'],'label':label,'created_at':now(),'mathematical_status':selection['mathematical_status'],'publication_is_not_acceptance':True,'task_commit':K['task_commit'],'files':rows}
 save(payload/'MANIFEST.json',manifest)
 lines=['# W9 real-compensation immutable object index','',selection['mathematical_status'],'','Publication does not upgrade mathematical evidence.','']
 for r in rows:
  if'reuse'in r:
   v=r['reuse'];url='https://github.com/ddd99-debug/single-far-field-root/blob/'+v['commit']+'/'+v['path']
  else:url=r['new_archive_path']
  lines.append('- ['+r['logical_path']+']('+url+') — SHA-256 `'+r['sha256']+'`')
 (payload/'INDEX.md').write_bytes(('\n'.join(lines)+'\n').encode())
 save(payload/'STATE_DELTA.json',{'activation_id':K['activation_id'],'verdict':'CHECKPOINT'if'COMPLETE'not in selection['mathematical_status']else selection.get('verdict','CHECKPOINT'),'status':selection['mathematical_status'],'canonical_modified':False,'old_goals_modified':False,'next_round_started':False})
 files=[]
 for p in sorted(payload.rglob('*')):
  if p.is_file():
   b=stable(p);files.append({'path':PREFIX+label+'/'+p.relative_to(payload).as_posix(),'payload_path':p.relative_to(payload).as_posix(),'bytes':len(b),'sha256':sha(b)})
 save(dest/'SNAPSHOT.json',{'label':label,'files':files,'local_before':repo_local(),'selection_sha256':sha((P/'PUBLISH_SELECTION.json').read_bytes())})
 print(json.dumps({'snapshot':str(dest),'new_paths':len(files),'logical_objects':len(rows)}))
def publish(label):
 dest=P/'snapshots'/label;snap=load(dest/'SNAPSHOT.json');assert not(dest/'PUBLISHED.json').exists()
 lock=P/'WRITER.lock';fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.write(fd,enc({'pid':os.getpid(),'at':now(),'activation':K['activation_id'],'label':label}));os.close(fd)
 try:
  ch.OP=dest/'http';ch.OP.mkdir(exist_ok=True);ch.WRITE=True
  main_before=remote_ref('main')['object']['sha'];pr_state=ch.api('pulls/91')
  assert all(pr_state[s]['repo']['private'] is True and pr_state[s]['repo']['full_name']=='ddd99-debug/single-far-field-root' for s in ['base','head']),'Repository not confirmed private; no publication'
  pr_before=pr_state['head']['sha']
  own=remote_ref(BRANCH);parent=own['object']['sha']if own else BASE
  if(P/'LAST_PUBLICATION.json').exists():assert parent==load(P/'LAST_PUBLICATION.json')['commit'],'Unexpected remote branch advance'
  commit=ch.api('git/commits/'+parent);entries=[]
  save(dest/'WRITE_INTENT.json',{'at':now(),'parent':parent,'branch':BRANCH,'owned_ref_before':own['object']['sha'] if own else None,'status':'BLOBS_THEN_SINGLE_OWN_REF'})
  for row in snap['files']:
   p=dest/'payload'/row['payload_path'];b=stable(p);assert len(b)==row['bytes']and sha(b)==row['sha256'];check_public(b,row['payload_path'])
   out=ch.api('git/blobs',{'content':base64.b64encode(b).decode(),'encoding':'base64'})
   assert out['sha']==hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
   assert row['path'].startswith(PREFIX+label+'/')
   entries.append({'path':row['path'],'mode':'100644','type':'blob','sha':out['sha']})
  tree=ch.api('git/trees',{'base_tree':commit['tree']['sha'],'tree':entries})
  made=ch.api('git/commits',{'message':'research: Rethlas W9 real-compensation '+label,'tree':tree['sha'],'parents':[parent]})
  save(dest/'CREATED_COMMIT.json',{'commit':made['sha'],'tree':tree['sha'],'parent':parent,'at':now()})
  current=remote_ref(BRANCH);assert(current['object']['sha']if current else None)==(own['object']['sha']if own else None),'Writer race; no force push'
  if own:ch.api('git/refs/heads/'+BRANCH,{'sha':made['sha'],'force':False},method='PATCH')
  else:ch.api('git/refs',{'ref':'refs/heads/'+BRANCH,'sha':made['sha']})
  assert remote_ref(BRANCH)['object']['sha']==made['sha']
  result={'at':now(),'activation_id':K['activation_id'],'commit':made['sha'],'parent':parent,'branch':BRANCH,'private_repository':True,'tree':tree['sha'],'new_paths':len(entries),'main_before':main_before,'main_after':remote_ref('main')['object']['sha'],'pr91_before':pr_before,'pr91_after':ch.api('pulls/91')['head']['sha'],'local_before':snap['local_before'],'local_after':repo_local(),'protected_write_requests':0}
  assert result['local_before']==result['local_after'],'Local checkout changed externally; investigate without reset'
  assert result['main_before']==result['main_after'] and result['pr91_before']==result['pr91_after'],'Protected remote refs changed; no reset'
  assert result['local_after']==load(A/'runtime/START_GUARD.json')['local'],'Local original branch/index differs from start'
  result['source_corpus_commit']=K['source_commit']
  save(dest/'PUBLISHED.json',result);print(json.dumps(result))
 finally:
  if lock.exists():lock.unlink()
def readback(label):
 dest=P/'snapshots'/label;pub=load(dest/'PUBLISHED.json');snap=load(dest/'SNAPSHOT.json')
 ch.OP=dest/'readback_http';ch.OP.mkdir(exist_ok=True);ch.WRITE=False;records=[]
 for row in snap['files']:
  b=ch.api('contents/'+urllib.parse.quote(row['path'],safe='/')+'?ref='+pub['commit'],raw=True)
  expected=(dest/'payload'/row['payload_path']).read_bytes()
  assert b==expected and sha(b)==row['sha256'],row['path']
  records.append({**row,'remote_commit':pub['commit'],'remote_bytes':len(b),'remote_sha256':sha(b),'raw_equal':True})
 out={'at':now(),'commit':pub['commit'],'activation_id':K['activation_id'],'all_new_paths_raw_equal':True,'files':records}
 save(dest/'REMOTE_READBACK.json',out)
 mapping={}
 for row in load(dest/'payload/MANIFEST.json')['files']:
  if'reuse'in row:v=row['reuse']
  else:v={'commit':pub['commit'],'path':PREFIX+label+'/'+row['new_archive_path']}
  mapping[row['logical_path']]={**v,'sha256':row['sha256'],'bytes':row['bytes']}
 save(P/'LAST_PUBLICATION.json',{'at':now(),'commit':pub['commit'],'label':label,'branch':BRANCH,'logical_mapping':mapping,'readback_path':str(dest/'REMOTE_READBACK.json'),'readback_sha256':sha((dest/'REMOTE_READBACK.json').read_bytes())})
 print(json.dumps({'commit':pub['commit'],'all_new_paths_raw_equal':True,'paths':len(records),'readback_sha256':sha((dest/'REMOTE_READBACK.json').read_bytes())}))
if __name__=='__main__':
 action,label=sys.argv[1:3]
 {'snapshot':snapshot,'publish':publish,'readback':readback}[action](label)
