"""Replay the strengthened entrywise bound check and compare full math data."""
from pathlib import Path
import subprocess,sys,json,datetime,hashlib
base=Path(__file__).resolve().parent
root=Path.cwd().resolve()
logs=root/'logs'/'relay001'/'continuation_013_second_order'
dest=base/'FINAL_ARITHMETIC_REVIEW.json'
if dest.exists(): raise FileExistsError(dest)
cmd=[sys.executable,'-B',str(base/'certify_second_order_load.py'),'--prefix','FULL_LOAD_FINAL_REPLAY']
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
cp=subprocess.run(cmd,capture_output=True,cwd=root)
for suffix,data in [('stdout',cp.stdout),('stderr',cp.stderr)]:
    p=logs/('full_load_final_replay.'+suffix+'.txt')
    if p.exists(): raise FileExistsError(p)
    p.write_bytes(data)
def normalized(name):
    d=json.loads((base/name).read_text()); d.pop('elapsed_seconds',None); return d
same=cp.returncode==0 and normalized('FULL_LOAD_001.json')==normalized('FULL_LOAD_FINAL.json')==normalized('FULL_LOAD_FINAL_REPLAY.json')
result={'started_utc':started,'command':cmd,'exit_code':cp.returncode,
        'all_original_and_strengthened_certificate_math_fields_equal':same,
        'strengthened_check':'all(abs(v)<10**6 for v in S), entry by entry; avoids treating Python max as an interval supremum',
        'retained_prior_source':'retained_versions/certify_second_order_load_v1.py',
        'final_source_sha256':hashlib.sha256((base/'certify_second_order_load.py').read_bytes()).hexdigest(),
        'passed':same,'native_verifier_invoked':False}
dest.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
if not same: raise SystemExit(1)
