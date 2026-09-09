"""Capture actual fresh local arithmetic runs. Never runs a native verifier.
All subprocess outputs are new files in the authorized namespace.
"""
from pathlib import Path
import subprocess, sys, json, hashlib, datetime

pid='relay001/continuation_013_second_order'
root=Path.cwd().resolve()
out=root/'results'/pid
logs=root/'logs'/pid
logs.mkdir(parents=True,exist_ok=True)
jobs=[
 ('first_order_replay',[root/'data'/f'{pid}.refs'/'c006'/'certify_complex_dipole.py','--output',out/'fresh_first_order_certificate_replay.json']),
 ('side_operator_replay',[out/'certify_side_operator.py','--output','SIDE_OPERATOR_REPLAY.json']),
 ('full_load_replay',[out/'certify_second_order_load.py','--prefix','FULL_LOAD_REPLAY']),
]
records=[]
for name,argv in jobs:
    so=logs/(name+'.stdout.txt'); se=logs/(name+'.stderr.txt')
    if so.exists() or se.exists(): raise FileExistsError(name)
    command=[sys.executable,'-B']+[str(x) for x in argv]
    start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    cp=subprocess.run(command,cwd=root,capture_output=True)
    so.write_bytes(cp.stdout); se.write_bytes(cp.stderr)
    rec={'name':name,'command':command,'started_utc':start,'exit_code':cp.returncode,
         'stdout':str(so.relative_to(root)),'stderr':str(se.relative_to(root))}
    records.append(rec)
    print(json.dumps(rec),flush=True)
    if cp.returncode: break
def same_json(a,b,omit=()):
    x=json.loads((out/a).read_text()); y=json.loads((out/b).read_text())
    for key in omit: x.pop(key,None); y.pop(key,None)
    return x==y
comparisons={}
if all(r['exit_code']==0 for r in records) and len(records)==3:
    comparisons={
       'first_order_full_json_equal':same_json('fresh_first_order_certificate.json','fresh_first_order_certificate_replay.json'),
       'side_operator_full_json_equal':same_json('SIDE_OPERATOR.json','SIDE_OPERATOR_REPLAY.json'),
       'full_load_all_math_fields_equal':same_json('FULL_LOAD_001.json','FULL_LOAD_REPLAY.json',('elapsed_seconds',)),
       'full_load_finite_json_equal':same_json('FULL_LOAD_001.finite.json','FULL_LOAD_REPLAY.finite.json')}
result={'runs':records,'comparisons':comparisons,'passed':len(records)==3 and all(r['exit_code']==0 for r in records) and all(comparisons.values()),
        'native_verifier_invoked':False}
dest=out/'REPLAY_REPORT.json'
if dest.exists(): raise FileExistsError(dest)
dest.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
if not result['passed']: raise SystemExit(1)
