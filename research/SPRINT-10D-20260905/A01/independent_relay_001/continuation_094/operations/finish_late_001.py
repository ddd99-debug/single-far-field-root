"""Complete byte checks after a tooling-only request-key mismatch; no rewrite/re-copy."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,subprocess
A=Path(__file__).resolve().parents[1];R=A.parent;REPO=R.parents[3];S=R/'.runtime/c018_native_lead_001/generation/staged_continuation/continuation_094'
FROZEN='b4967d7ef36138eab49376563c45348ac0b0be41';late=S/'input/late';sha=lambda b:hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.run(['git','--no-optional-locks','-c','core.fsmonitor=false','-c','core.longpaths=true',*args],cwd=REPO,capture_output=True,check=True,env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_NO_LAZY_FETCH='1')).stdout
request=json.loads((S/'LATE_INPUT_REQUEST.json').read_bytes());assert request['frozen_commit']==FROZEN
receipt={'observed_utc':datetime.now(timezone.utc).isoformat(),'frozen':FROZEN,'request_sha256':sha((S/'LATE_INPUT_REQUEST.json').read_bytes()),'first_report_pins':{},'files':[],'absent':[],'manifests':[],'tool_error':'Initial delivery copied exact files but failed on assumed informal_statement/informal_proof keys. Actual frozen schema statement/proof inspected; no file content changed.','isolation':'Not for C_TORUS/D_DEGREE until their FIRST_REPORTs are frozen'}
for role in ['A_MATRIX','B_SECTION','E_TERMINAL']:
 raw=(S/'reviews'/role/'FIRST_REPORT.md').read_bytes();receipt['first_report_pins'][role]={'sha256':sha(raw),'bytes':len(raw)}
for row in request['requests']:
 path=row['repository_path']
 if path.endswith('/'):
  name=path.strip('/').split('/')[-1]+'_FILE_MANIFEST.json';m=json.loads((late/name).read_bytes());assert m['frozen']==FROZEN
  for f in m['files']:
   raw=git('show',FROZEN+':'+f['repository_path']);assert sha(raw)==f['sha256'] and len(raw)==f['bytes']
  receipt['manifests'].append({'name':name,'sha256':sha((late/name).read_bytes()),'files':len(m['files'])})
 else:
  dest=path.split('/')[-1]
  if dest=='RETURN_BINDING.json':receipt['absent'].append(path);path=path[:-len(dest)]+'RETURN_BINDING_REQ1.json';dest='RETURN_BINDING_REQ1.json'
  raw=git('show',FROZEN+':'+path);assert raw==(late/dest).read_bytes();receipt['files'].append({'repository_path':path,'destination':dest,'sha256':sha(raw),'bytes':len(raw)})
req=json.loads((late/'req1.json').read_bytes())
assert req['statement'].encode()==(S/'input/frozen/SUBMITTED_STATEMENT_REQ1.md').read_bytes()
assert req['proof'].encode()==(S/'input/frozen/SUBMITTED_PROOF_REQ1.md').read_bytes()
receipt['request_strings_equal_frozen_S_P']=True
for dest in [late/'DELIVERY_RECEIPT.json',A/'runtime/LATE_INPUT_DELIVERY_001.json']:
 with dest.open('x',encoding='utf8') as f:json.dump(receipt,f,ensure_ascii=False,indent=2)
print(json.dumps({'exact_files':len(receipt['files']),'manifests':len(receipt['manifests']),'absent_corrected':receipt['absent'],'request_strings_equal':True,'no_frozen_bytes_changed':True},indent=2))
