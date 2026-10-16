import sys,json,subprocess,hashlib
from pathlib import Path
from datetime import datetime,timezone
R=Path(__file__).resolve().parent
repo=R.parents[4]
base=R/'native/generation/data/cb2d/CB2D-R001-20261016.refs'
spec=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
receipts=[]
for row in spec:
    ref,path,local=row['ref'],row['path'],row['local_path']
    if subprocess.run(['git','cat-file','-e',ref+'^{commit}'],cwd=repo,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:
        subprocess.run(['git','fetch','--no-tags','--depth=1','origin',ref],cwd=repo,check=True)
    p=subprocess.run(['git','show',ref+':'+path],cwd=repo,capture_output=True)
    receipt={**row,'at_utc':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode}
    if p.returncode:
        receipt['stderr']=p.stderr.decode('utf-8','replace')
    else:
        dest=(base/local).resolve()
        if not dest.is_relative_to(base.resolve()): raise RuntimeError('Outside isolated source directory')
        if dest.exists() and dest.read_bytes()!=p.stdout: raise RuntimeError('Existing source bytes differ; no overwrite')
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(p.stdout)
        receipt.update(bytes=len(p.stdout),sha256=hashlib.sha256(p.stdout).hexdigest(),git_blob_sha1=hashlib.sha1(b'blob '+str(len(p.stdout)).encode()+b'\0'+p.stdout).hexdigest(),status='ACQUIRED_NOT_READ_BY_SUPERVISOR')
    receipts.append(receipt)
with (base/'SOURCE_ADDITIONS.jsonl').open('a',encoding='utf-8') as out:
    for row in receipts:out.write(json.dumps(row,ensure_ascii=False)+'\n')
print(json.dumps(receipts,ensure_ascii=False,indent=2))
