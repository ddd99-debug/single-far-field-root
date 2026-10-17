from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote
import hashlib, json, subprocess

R=Path(__file__).resolve().parent
repo=R.parents[4]
G=R/'native/generation'
refs=G/'data/cb2d/CB2D-R001-20261016.refs'
commit='c66cf34a1c866971627fbbf57b34439e2fb70628'
paths=[
 'research/CB2D_UNIQUENESS/rounds/R003/results/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md',
 'research/CB2D_UNIQUENESS/rounds/R003/results/QUANTIFIER_AND_LITERATURE.md',
]
def now(): return datetime.now(timezone.utc).isoformat()
def write(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
request={'saved_before_acquisition_at_utc':now(),'fixed_commit':commit,'paths':paths,
         'native_request_sha256':hashlib.sha256((G/'runtime/SOURCE_REQUESTS.md').read_bytes()).hexdigest(),
         'scope':'Read-only exact committed sources; new copies only in R005. Acquisition is not proof reading.'}
target=R/'SOURCE_REQUEST_001_ACTUAL_RETURN.json'
assert not target.exists()
write(R/'SOURCE_REQUEST_001_ACQUISITION_REQUEST.json',request)
records=[]
for i,path in enumerate(paths,1):
    b=subprocess.check_output(['git','show',commit+':'+path],cwd=repo)
    old=(repo/path).read_bytes()
    assert b==old, 'Old working byte differs from specified baseline: '+path
    rel=path.split('research/CB2D_UNIQUENESS/rounds/',1)[1]
    dest=refs/rel
    assert not dest.exists(), 'Do not overwrite an acquired source.'
    endpoint='repos/ddd99-debug/single-far-field-root/contents/'+quote(path,safe='/')+'?ref='+commit
    argv=['wsl','-e','gh','api',endpoint,'-H','Accept: application/vnd.github.raw+json']
    ret=subprocess.run(argv,cwd=repo,capture_output=True,timeout=90)
    raw=R/f'SOURCE_REQUEST_001_REMOTE_{i}.bin'
    raw.write_bytes(ret.stdout)
    entry={'repository_path':path,'fixed_commit':commit,'local_reference':str(dest.relative_to(G)).replace('\\','/'),
           'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),
           'status':'ACQUIRED_NOT_READ','actual_read_at_utc':now(),'argv':argv,'returncode':ret.returncode,
           'remote_bytes':len(ret.stdout),'remote_sha256':hashlib.sha256(ret.stdout).hexdigest(),
           'remote_raw_file':raw.name,'stderr':ret.stderr.decode('utf-8',errors='replace'),
           'fixed_commit_remote_byte_equal':ret.returncode==0 and ret.stdout==b}
    records.append(entry)
    write(target,{'records':records,'complete':False})
    assert entry['fixed_commit_remote_byte_equal'], 'Preserve mismatch and inspect before retry.'
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(b)
write(target,{'records':records,'complete':True,'all_remote_byte_equal':True})
write(refs/'ADDITIONAL_SOURCE_INDEX_001.json',{'scope':'Acquisition is not reading; original baseline index unchanged.','records':records})
write(G/'runtime/SOURCE_REQUEST_001_ACTUAL_RETURN.json',{'records':records,'complete':True,'all_remote_byte_equal':True})
print(json.dumps({'files':len(records),'all_remote_byte_equal':True,'acquired_at_utc':now()}))
