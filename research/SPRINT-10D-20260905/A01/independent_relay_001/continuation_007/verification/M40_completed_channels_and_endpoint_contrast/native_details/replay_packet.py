"""Extract only submitted executable/check artifacts verbatim; replay in isolation."""
from pathlib import Path
import hashlib,json,subprocess,sys,datetime

ROOT=Path(__file__).resolve().parent
PROMPT=ROOT/'prompt.md'
SOURCES=('exact_coefficient_checks_stdlib.py','exact_angular_checks.py','certify_complex_dipole.py','actual_N_interval_evaluation_v3.py')

def extract():
    data=PROMPT.read_bytes()
    records=[]
    for name in SOURCES:
        marker=('# Complete accompanying file: '+name).encode()
        start=data.index(marker)
        fence=data.index(b'```python',start)
        a=data.index(b'\n',fence)+1
        end=data.index(b'\n```',a)
        raw=data[a:end]
        if not raw.endswith(b'\n'):raw+=b'\n'
        folder=ROOT/'replay'/name.removesuffix('.py')
        folder.mkdir(parents=True,exist_ok=True)
        dest=folder/name
        if dest.exists() and dest.read_bytes()!=raw:raise RuntimeError('Preserve existing differing source')
        dest.write_bytes(raw)
        records.append({'filename':name,'path':str(dest),'prompt_start_byte':a,'prompt_end_byte':end,'sha256':hashlib.sha256(raw).hexdigest(),'normalization':'Closing-fence separator excluded; final newline retained.'})
    (ROOT/'replay_source_bindings.json').write_text(json.dumps({'prompt_sha256':hashlib.sha256(data).hexdigest(),'sources':records},indent=2)+'\n',encoding='utf-8')
    print(json.dumps(records,indent=2))

def replay(name):
    if name not in SOURCES:raise ValueError(name)
    path=ROOT/'replay'/name.removesuffix('.py')/name
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    with path.with_suffix('.stdout.log').open('wb') as out,path.with_suffix('.stderr.log').open('wb') as err:
        run=subprocess.run([sys.executable,'-X','utf8',str(path)],cwd=path.parent,stdout=out,stderr=err)
    info={'source':str(path),'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'interpreter':sys.executable,'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':run.returncode}
    path.with_suffix('.execution.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(info,indent=2))
    sys.exit(run.returncode)

if __name__=='__main__':
    if len(sys.argv)==1:extract()
    else:replay(sys.argv[1])
