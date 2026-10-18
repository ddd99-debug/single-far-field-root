"""Recovery-only fixed-commit archival and exact remote readback."""
from pathlib import Path
import json,subprocess,hashlib,datetime,sys,concurrent.futures
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];R=ROOT/'runtime';D=ROOT/'delivery'
PREFIX=ROOT.relative_to(REPO).as_posix()+'/'
BRANCH='root/cb2d-r006-review-recovery-01-20261018'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
def isolation():
 old=json.loads((R/'OLD_ROUNDS_BYTE_BASELINE.json').read_text(encoding='utf-8'));bad=[]
 for e in old['files']:
  p=REPO/e['path']
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=e['sha256']:bad.append(e['path'])
 observed=set()
 for n in range(1,7):
  p=REPO/f'research/CB2D_UNIQUENESS/rounds/R{n:03d}'
  for f in p.rglob('*'):
   if f.is_file() and not any(s in {'.git','__pycache__'} for s in f.relative_to(p).parts):observed.add(f.relative_to(REPO).as_posix())
 before={e['path'] for e in old['files']}
 report={'at_utc':now(),'old_file_count':len(before),'byte_changes':bad,'old_path_additions':sorted(observed-before),'old_path_deletions':sorted(before-observed),'all_unchanged':not bad and before==observed}
 put(D/'OLD_ROUNDS_ISOLATION.json',report);assert report['all_unchanged'],report
 return report
def publish(tag,paths):
 assert git('branch','--show-current').decode().strip()==BRANCH
 assert not git('diff','--cached','--name-only').strip(),'Do not adopt unrelated staging'
 isolation()
 assert paths and len(set(paths))==len(paths) and all(p.startswith(PREFIX) for p in paths)
 for p in paths:assert (REPO/p).is_file()
 pathfile=R/f'{tag}_PATHS.txt';pathfile.write_text('\n'.join(paths)+'\n',encoding='utf-8')
 req={'at_utc':now(),'tag':tag,'branch':BRANCH,'parent':git('rev-parse','HEAD').decode().strip(),'files':paths,'message':f'CB2D R006 recovery: {tag} (finite postmortem only)'}
 put(R/f'{tag}_REQUEST.json',req)
 add=subprocess.run(['git','add','-f','--pathspec-from-file='+str(pathfile)],cwd=REPO,capture_output=True)
 put(R/f'{tag}_ADD_RETURN.json',{'at_utc':now(),'code':add.returncode,'stdout':add.stdout.decode(errors='replace'),'stderr':add.stderr.decode(errors='replace')});add.check_returncode()
 staged=git('diff','--cached','--name-only').decode().splitlines();assert staged and all(p.startswith(PREFIX) for p in staged)
 # Bind the sealed content manifest to exact staged bytes, including files updated
 # by the isolation check. Preserve the earlier preparation snapshot separately.
 mp=D/f'{tag}_CONTENT_MANIFEST.json'
 if mp.exists() and mp.relative_to(REPO).as_posix() in staged:
  (D/f'{tag}_PRESTAGE_CONTENT_MANIFEST.json').write_bytes(mp.read_bytes())
  manifest=json.loads(mp.read_text(encoding='utf-8'))
  manifest['at_utc']=now();manifest['byte_scope']='Exact staged Git index bytes, excluding this self-referential manifest.'
  manifest['files']=[{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for p in staged if p!=mp.relative_to(REPO).as_posix() for b in [git('show',':'+p)]]
  put(mp,manifest)
  subprocess.run(['git','add','-f','--',mp.relative_to(REPO).as_posix()],cwd=REPO,check=True)
 # Same per-command author identity as the fixed R006 publication flow; no config mutation.
 commit=subprocess.run(['git','-c','user.name=ddd99-debug','-c','user.email=291098338+ddd99-debug@users.noreply.github.com','commit','-m',req['message']],cwd=REPO,capture_output=True)
 put(R/f'{tag}_COMMIT_RETURN.json',{'at_utc':now(),'code':commit.returncode,'stdout':commit.stdout.decode(errors='replace'),'stderr':commit.stderr.decode(errors='replace')});commit.check_returncode()
 ref=git('rev-parse','HEAD').decode().strip()
 args=['wsl','-e','git','-C','/mnt/g/CB2D-R001-20261016','-c','credential.helper=','-c','credential.helper=!gh auth git-credential','push','origin',BRANCH]
 put(R/f'{tag}_PUSH_REQUEST.json',{'at_utc':now(),'argv':args,'commit':ref})
 push=subprocess.run(args,cwd=REPO,capture_output=True,timeout=55)
 put(R/f'{tag}_PUSH_RETURN.json',{'at_utc':now(),'code':push.returncode,'stdout':push.stdout.decode(errors='replace'),'stderr':push.stderr.decode(errors='replace')});push.check_returncode()
 put(D/f'{tag}_PUBLICATION.json',{'at_utc':now(),'commit':ref,'branch':BRANCH,'files':staged})
 return ref,staged
def readback(tag,ref,paths):
 def one(path):
  expected=git('show',ref+':'+path)
  args=['wsl','-e','gh','api','-H','Accept: application/vnd.github.raw+json','repos/ddd99-debug/single-far-field-root/contents/'+path+'?ref='+ref]
  result=subprocess.run(args,capture_output=True,timeout=55)
  return {'path':path,'code':result.returncode,'expected_bytes':len(expected),'received_bytes':len(result.stdout),'expected_sha256':hashlib.sha256(expected).hexdigest(),'remote_sha256':hashlib.sha256(result.stdout).hexdigest(),'byte_equal':result.returncode==0 and result.stdout==expected,'stderr':result.stderr.decode(errors='replace')}
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:items=list(pool.map(one,paths))
 report={'at_utc':now(),'commit':ref,'branch':BRANCH,'mode':'GitHub contents API raw at exact fixed commit','files':items,'all_equal':all(x['byte_equal'] for x in items)}
 put(D/f'{tag}_REMOTE_READBACK.json',report)
 assert report['all_equal'],[x['path'] for x in items if not x['byte_equal']]
 return report
if __name__=='__main__':
 if sys.argv[1]=='isolation':print(json.dumps(isolation()))
