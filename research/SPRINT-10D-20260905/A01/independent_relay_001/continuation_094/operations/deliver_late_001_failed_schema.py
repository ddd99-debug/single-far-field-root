"""Requested frozen late comparison input, only after first reports are saved."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,subprocess
A=Path(__file__).resolve().parents[1];R=A.parent;REPO=R.parents[3];S=R/'.runtime/c018_native_lead_001/generation/staged_continuation/continuation_094'
FROZEN='b4967d7ef36138eab49376563c45348ac0b0be41';prefix=R.relative_to(REPO).as_posix();now=lambda:datetime.now(timezone.utc).isoformat();sha=lambda b:hashlib.sha256(b).hexdigest()
def new(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def save(p,x):new(p,(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode())
def git(*args):return subprocess.run(['git','--no-optional-locks','-c','core.fsmonitor=false','-c','core.longpaths=true',*args],cwd=REPO,capture_output=True,check=True,env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_NO_LAZY_FETCH='1')).stdout
request=json.loads((S/'LATE_INPUT_REQUEST.json').read_bytes());assert request['frozen_commit']==FROZEN
pins={}
for role in ['A_MATRIX','B_SECTION','E_TERMINAL']:
 raw=(S/'reviews'/role/'FIRST_REPORT.md').read_bytes();pins[role]={'sha256':sha(raw),'bytes':len(raw)}
late=S/'input/late';assert not late.exists(),'Already delivered; do not overwrite'
all_paths=set(git('ls-tree','-r','--name-only',FROZEN,'--',prefix+'/continuation_093').decode().splitlines())
receipt={'observed_utc':now(),'frozen':FROZEN,'request_sha256':sha((S/'LATE_INPUT_REQUEST.json').read_bytes()),'first_report_pins':pins,'files':[],'absent':[],'manifests':[],'isolation':'Not for C_TORUS/D_DEGREE until their FIRST_REPORTs are frozen'}
for row in request['requests']:
 path=row['repository_path']
 if path.endswith('/'):
  paths=sorted(x for x in all_paths if x.startswith(path));manifest=[]
  for x in paths:
   raw=git('show',FROZEN+':'+x);manifest.append({'repository_path':x,'sha256':sha(raw),'bytes':len(raw)})
  name=path.strip('/').split('/')[-1]+'_FILE_MANIFEST.json';save(late/name,{'frozen':FROZEN,'directory':path,'files':manifest,'contents_not_yet_staged':True});receipt['manifests'].append(name)
 elif path in all_paths:
  raw=git('show',FROZEN+':'+path);name=path.split('/')[-1];new(late/name,raw);receipt['files'].append({'repository_path':path,'destination':name,'sha256':sha(raw),'bytes':len(raw)})
 else:
  receipt['absent'].append(path)
  if path.endswith('/RETURN_BINDING.json'):
   actual=path[:-len('RETURN_BINDING.json')]+'RETURN_BINDING_REQ1.json';assert actual in all_paths
   raw=git('show',FROZEN+':'+actual);new(late/'RETURN_BINDING_REQ1.json',raw);receipt['files'].append({'repository_path':actual,'destination':'RETURN_BINDING_REQ1.json','sha256':sha(raw),'bytes':len(raw),'locator_correction_only':True})
req=json.loads((late/'req1.json').read_bytes());assert sha(req['informal_statement'].encode())=='1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d';assert sha(req['informal_proof'].encode())=='77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'
receipt['request_strings_equal_frozen_S_P']=True
save(late/'DELIVERY_RECEIPT.json',receipt);save(A/'runtime/LATE_INPUT_DELIVERY_001.json',receipt)
print(json.dumps({'files':len(receipt['files']),'manifests':receipt['manifests'],'absent':receipt['absent'],'first_reports_pinned':list(pins),'exact_request_strings':True},indent=2))
