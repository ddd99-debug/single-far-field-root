"""R017-only fixed commit publication. No old-round restoration or shared config changes."""
from pathlib import Path
import json,subprocess,hashlib,datetime,concurrent.futures,sys
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];R=ROOT/'runtime';D=ROOT/'delivery'
PREFIX=ROOT.relative_to(REPO).as_posix()+'/';BRANCH='root/cb2d-r017-20261021'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
def isolation(tag):
 old=json.loads((R/'PROTECTED_ENTRY_BASELINE.json').read_text(encoding='utf-8'));bad=[]
 for e in old['files']:
  p=REPO/e['path']
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=e['sha256']:bad.append(e['path'])
 observed=set()
 roots=[REPO/f'research/CB2D_UNIQUENESS/rounds/R{n:03d}' for n in range(1,17)]+[REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01']
 for root in roots:
  for p in root.rglob('*'):
   if p.is_file() and not any(s in {'.git','__pycache__'} for s in p.relative_to(root).parts):observed.add(p.relative_to(REPO).as_posix())
 before={e['path'] for e in old['files']}
 report={'at_utc':now(),'basis':'actual R017 entry, including pre-existing R012 input modifications and missing recovery helper','file_count':len(before),'byte_changes':bad,'additions':sorted(observed-before),'deletions':sorted(before-observed),'all_unchanged':not bad and before==observed}
 put(D/f'{tag}_ISOLATION.json',report);assert report['all_unchanged'],report
 return report
def publish(tag,paths):
 assert git('branch','--show-current').decode().strip()==BRANCH
 assert not git('diff','--cached','--name-only').strip(),'Do not adopt unrelated staging'
 isolation(tag)
 paths=sorted(set(paths));assert paths and all(p.startswith(PREFIX) and (REPO/p).is_file() for p in paths)
 pathfile=R/f'{tag}_PATHS.txt';pathfile.write_text('\n'.join(paths)+'\n',encoding='utf-8')
 request={'at_utc':now(),'tag':tag,'branch':BRANCH,'parent':git('rev-parse','HEAD').decode().strip(),'files':paths,'message':f'CB2D R017: {tag}'};put(R/f'{tag}_REQUEST.json',request)
 add=subprocess.run(['git','add','-f','--pathspec-from-file='+str(pathfile)],cwd=REPO,capture_output=True);put(R/f'{tag}_ADD_RETURN.json',{'at_utc':now(),'code':add.returncode,'stdout':add.stdout.decode(errors='replace'),'stderr':add.stderr.decode(errors='replace')});add.check_returncode()
 staged=git('diff','--cached','--name-only').decode().splitlines();assert staged and all(p.startswith(PREFIX) for p in staged)
 index_checks=[{'path':p,'local_bytes_equal_index':(REPO/p).read_bytes()==git('show',':'+p)} for p in staged]
 put(R/f'{tag}_INDEX_BYTE_AUDIT.json',{'at_utc':now(),'files':index_checks,'all_equal':all(x['local_bytes_equal_index'] for x in index_checks)});assert all(x['local_bytes_equal_index'] for x in index_checks),'Do not publish normalized bytes as original bytes'
 manifest={'at_utc':now(),'scope':'Exact staged index; manifest excludes itself','files':[{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for p in staged for b in [git('show',':'+p)]]}
 mp=D/f'{tag}_CONTENT_MANIFEST.json';put(mp,manifest);subprocess.run(['git','add','-f','--',mp.relative_to(REPO).as_posix()],cwd=REPO,check=True)
 commit=subprocess.run(['git','-c','user.name=ddd99-debug','-c','user.email=291098338+ddd99-debug@users.noreply.github.com','commit','-m',request['message']],cwd=REPO,capture_output=True);put(R/f'{tag}_COMMIT_RETURN.json',{'at_utc':now(),'code':commit.returncode,'stdout':commit.stdout.decode(errors='replace'),'stderr':commit.stderr.decode(errors='replace')});commit.check_returncode()
 ref=git('rev-parse','HEAD').decode().strip();staged=git('diff-tree','--no-commit-id','--name-only','-r',ref).decode().splitlines();assert all(p.startswith(PREFIX) for p in staged)
 args=['wsl','-e','git','-C','/mnt/g/CB2D-R001-20261016','-c','credential.helper=','-c','credential.helper=!gh auth git-credential','-c','http.postBuffer=16777216','push','origin',BRANCH];put(R/f'{tag}_PUSH_REQUEST.json',{'at_utc':now(),'argv':args,'commit':ref})
 push=subprocess.run(args,capture_output=True,timeout=55);put(R/f'{tag}_PUSH_RETURN.json',{'at_utc':now(),'code':push.returncode,'stdout':push.stdout.decode(errors='replace'),'stderr':push.stderr.decode(errors='replace')});push.check_returncode()
 put(D/f'{tag}_PUBLICATION.json',{'at_utc':now(),'commit':ref,'branch':BRANCH,'files':staged});return ref,staged
def readback(tag,ref,paths):
 def one(path):
  expected=git('show',ref+':'+path);args=['wsl','-e','gh','api','-H','Accept: application/vnd.github.raw+json','repos/ddd99-debug/single-far-field-root/contents/'+path+'?ref='+ref]
  try:
   x=subprocess.run(args,capture_output=True,timeout=55);return {'path':path,'code':x.returncode,'expected_bytes':len(expected),'received_bytes':len(x.stdout),'expected_sha256':hashlib.sha256(expected).hexdigest(),'remote_sha256':hashlib.sha256(x.stdout).hexdigest(),'byte_equal':x.returncode==0 and x.stdout==expected,'stderr':x.stderr.decode(errors='replace')}
  except Exception as e:return {'path':path,'byte_equal':False,'error':repr(e)}
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:items=list(pool.map(one,paths))
 report={'at_utc':now(),'commit':ref,'branch':BRANCH,'mode':'GitHub raw contents API exact fixed commit','files':items,'all_equal':all(x['byte_equal'] for x in items)};put(D/f'{tag}_REMOTE_READBACK_001.json',report)
 failures=[x['path'] for x in items if not x['byte_equal']]
 if failures:
  retries=[one(p) for p in failures];put(D/f'{tag}_REMOTE_READBACK_RETRY.json',{'at_utc':now(),'commit':ref,'files':retries,'first_receipt_preserved':True})
  combined={x['path']:x for x in items};combined.update({x['path']:x for x in retries});items=list(combined.values())
 final={'at_utc':now(),'commit':ref,'file_count':len(items),'all_equal':all(x['byte_equal'] for x in items),'files':items};put(D/f'{tag}_REMOTE_READBACK.json',final)
 assert final['all_equal'];return final
if __name__=='__main__':
 tag=sys.argv[1];selection=json.loads((R/f'{tag}_SELECTION.json').read_text(encoding='utf-8'));ref,paths=publish(tag,selection['paths']);report=readback(tag,ref,paths);print(json.dumps({'commit':ref,'files':len(paths),'all_equal':report['all_equal']}))
