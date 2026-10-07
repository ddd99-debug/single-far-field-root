from pathlib import Path
import subprocess,sys,hashlib,json,datetime
ROOT=Path.cwd().resolve();PID='relay001/continuation_016_mellin_borel'
OUT=ROOT/'results'/PID;LOG=ROOT/'logs'/PID
cmds=[('m02',[str(OUT/'certify_blocks.py'),'02']),('local_mellin',[str(OUT/'local_mellin_exact.py')])]
rows=[]
for name,args in cmds:
    start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    command=[sys.executable,'-Xutf8','-B']+args
    result=subprocess.run(command,cwd=ROOT,capture_output=True)
    for suffix,data in [('stdout',result.stdout),('stderr',result.stderr)]:
        path=LOG/f'{name}.{suffix}.txt';assert not path.exists();path.write_bytes(data)
    row={'name':name,'command':command,'start_utc':start,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'returncode':result.returncode,'source_sha256':hashlib.sha256(Path(args[0]).read_bytes()).hexdigest(),'stdout_sha256':hashlib.sha256(result.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(result.stderr).hexdigest()}
    rows.append(row);print(json.dumps(row),flush=True)
path=LOG/'execution.json';assert not path.exists();path.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
if any(r['returncode'] for r in rows):sys.exit(1)
