from pathlib import Path
import json,hashlib,subprocess,datetime,shutil,os
ROOT=Path(__file__).resolve().parents[1]; REPO=ROOT.parents[3]; R=ROOT/'runtime'
TASK='8ccd9e6453c15edc5b2ea77d1bc20fc185bc2533'; BASE='e4dbeae4ff28f0e7932890a87d65a255498d63f6'
REC=REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'INPUT_VERIFICATION.json').exists(),'No duplicate preparation'
assert git('rev-parse','HEAD').decode().strip()==BASE
prefix='research/CB2D_UNIQUENESS/rounds/R007/'
manifest=json.loads(git('show',TASK+':'+prefix+'MANIFEST.json'))
checks=[]
for name in ['TASK.md','MATH_START.md','SOURCES.json','MANIFEST.json']:
 b=git('show',TASK+':'+prefix+name); row=next((x for x in manifest['files'] if x['path']==name),None)
 actual={'path':name,'bytes':len(b),'sha256':sha(b),'git_blob_sha1':git('rev-parse',TASK+':'+prefix+name).decode().strip()}
 if row:assert all(actual[k]==row[k] for k in ['bytes','sha256','git_blob_sha1'])
 p=ROOT/name;assert not p.exists();p.write_bytes(b);checks.append(actual)
sources=json.loads((ROOT/'SOURCES.json').read_text(encoding='utf-8'));source_checks=[]
for s in sources['sources']:
 b=git('show',s['ref']+':'+s['path']);current=git('show',BASE+':'+s['path'])
 assert b==current
 source_checks.append({**s,'bytes':len(b),'sha256':sha(b),'same_at_sealed_baseline':True})
status=git('status','--porcelain=v1','-uall').decode('utf-8')
(R/'ENTRY_GIT_STATUS.txt').write_text(status,encoding='utf-8')
old=[]
for base in [REPO/'research/CB2D_UNIQUENESS/rounds'/f'R00{i}' for i in range(1,7)]+[REC]:
 for p in sorted(base.rglob('*')):
  if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(base).parts):
   b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
put(R/'PROTECTED_ENTRY_BASELINE.json',{'at_utc':now(),'basis':'actual entry files; preserve pre-existing deletion of recovery/native/checker/results/review_read.py','files':old})
branch='root/cb2d-r007-20261018';assert not git('branch','--list',branch).strip()
cmd=['git','switch','-c',branch,BASE];put(R/'BRANCH_REQUEST.json',{'at_utc':now(),'argv':cmd})
x=subprocess.run(cmd,cwd=REPO,capture_output=True);put(R/'BRANCH_RETURN.json',{'at_utc':now(),'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')});x.check_returncode()
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
put(R/'INPUT_VERIFICATION.json',{'at_utc':now(),'status':'PASS','task_commit':TASK,'baseline':BASE,'files':checks,'sources':source_checks,'protected_files':len(old),'branch':branch,'task_commit_checked_out':False})
print(json.dumps({'status':'PASS','files':checks,'source_count':len(source_checks),'protected_files':len(old),'branch':branch}))
