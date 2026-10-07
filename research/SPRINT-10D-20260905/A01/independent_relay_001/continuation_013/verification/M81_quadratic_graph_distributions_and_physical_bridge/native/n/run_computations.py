"""Run supplied mathematical programs, preserving exit status and fresh raw logs."""
from pathlib import Path
import json,subprocess,sys,time
root=Path(__file__).resolve().parent/'computations'
records=[]
for script,args,expected in [('check_graph_mechanisms_v1.py',['--output','V1_ATTEMPT.json'],1),('check_graph_mechanisms.py',[],0),('check_paraboloid_integrals.py',[],0)]:
    start=time.time()
    command=[sys.executable,'-B',str(root/script),*args]
    proc=subprocess.run(command,cwd=root,capture_output=True)
    for suffix,data in [('stdout',proc.stdout),('stderr',proc.stderr)]:
        with (root/(script+'.replay.'+suffix+'.txt')).open('xb') as f:f.write(data)
    record={'script':script,'command':command,'returncode':proc.returncode,'expected_returncode':expected,'elapsed_seconds':time.time()-start}
    records.append(record)
    print(json.dumps(record),flush=True)
    if proc.returncode!=expected: raise RuntimeError(record)
with (root/'REPLAY_RUNS.json').open('x',encoding='utf-8') as f:json.dump(records,f,indent=2)
