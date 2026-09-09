"""Extract computational blocks only, and replay inside this new audit layout."""
from pathlib import Path
import json, hashlib, subprocess, sys, datetime, shutil

out=Path(__file__).resolve().parent
packet=out.parent/'prompt.md'
lines=packet.read_text(encoding='utf-8').splitlines()
assert sys.executable.lower().replace('\\','/') == 'c:/users/dell/src/rethlas/agents/generation/.venv-win/scripts/python.exe'
blocks=[
 ('data/relay001/continuation_013_central_range.refs/c006/certify_complex_dipole.py',1342,1472),
 ('submitted/FIRST_ORDER.json',1481,1666),
 ('audit/second_order/certify_side_operator.py',1675,1734),
 ('submitted/SIDE_OPERATOR.json',1743,1895),
 ('audit/second_order/probe_second_order.py',1904,2026),
 ('audit/second_order/certify_second_order_load.py',2035,2146),
 ('submitted/FULL_LOAD_FINAL.json',2155,2234),
 ('audit/central_range/certify_homogeneous_family.py',3526,3602),
 ('submitted/COMPACT_INVERSE_CERTIFICATE.json',3612,3612),
 ('audit/kernel_helper/check_algebra.py',4159,4388),
 ('submitted/EXACT_ALGEBRA_V2.json',4398,4409),
 ('audit/central_range/check_global_family.py',4419,4461),
 ('submitted/GLOBAL_FAMILY.json',4471,4599),
 ('audit/kernel_helper/check_algebra_v1.py',5944,6174),
 ('submitted/EXACT_ALGEBRA_v1.json',6181,6193),
]
manifest=[]
for rel,start,end in blocks:
    dest=out/rel
    assert not dest.exists(),dest
    dest.parent.mkdir(parents=True,exist_ok=True)
    raw=('\n'.join(lines[start-1:end])+'\n').encode()
    dest.write_bytes(raw)
    if dest.suffix=='.py': compile(raw,str(dest),'exec')
    if dest.suffix=='.json': json.loads(raw)
    manifest.append({'path':rel,'prompt_lines':[start,end],'normalized_sha256':hashlib.sha256(raw).hexdigest()})
(out/'EXTRACTION_MANIFEST.json').write_text(json.dumps({'packet_sha256':hashlib.sha256(packet.read_bytes()).hexdigest(),'note':'Only computational source/JSON blocks extracted; mathematical proof not split by utility code. LF normalization as supplied assembly. No full stored 699-row scan or redundant full-family source JSON was read.','files':manifest},indent=2)+'\n')
logs=out/'logs'; logs.mkdir(exist_ok=True)
runs=[]
def run(stem,rel,*args):
    command=[sys.executable,'-B',str(out/rel),*map(str,args)]
    cp=subprocess.run(command,cwd=out,capture_output=True)
    (logs/(stem+'.stdout.txt')).write_bytes(cp.stdout)
    (logs/(stem+'.stderr.txt')).write_bytes(cp.stderr)
    runs.append({'stem':stem,'command':command,'exit_code':cp.returncode})
    (out/'REPLAY_RUNS.json').write_text(json.dumps(runs,indent=2)+'\n')
    print(stem,cp.returncode,flush=True)
    assert cp.returncode==0,(stem,cp.stderr.decode(errors='replace'))
run('first_order','data/relay001/continuation_013_central_range.refs/c006/certify_complex_dipole.py')
source=out/'data/relay001/continuation_013_central_range.refs/c006/complex_dipole_certificate.json'
sidebase=out/'data/relay001/continuation_013_second_order.refs/c006'
sidebase.mkdir(parents=True,exist_ok=True)
shutil.copyfile(source,sidebase/source.name)
run('side_inverse','audit/second_order/certify_side_operator.py','--output','SIDE_REPLAY.json')
run('entire_load','audit/second_order/certify_second_order_load.py','--prefix','FULL_LOAD_REPLAY')
run('homogeneous_family','audit/central_range/certify_homogeneous_family.py','--output','FAMILY_REPLAY.json')
run('helper_v2','audit/kernel_helper/check_algebra.py','--output','EXACT_ALGEBRA_V2_REPLAY.json')
run('helper_v1','audit/kernel_helper/check_algebra_v1.py','--output','EXACT_ALGEBRA_V1_REPLAY.json')
run('global_family','audit/central_range/check_global_family.py','--output','GLOBAL_FAMILY_REPLAY.json')
