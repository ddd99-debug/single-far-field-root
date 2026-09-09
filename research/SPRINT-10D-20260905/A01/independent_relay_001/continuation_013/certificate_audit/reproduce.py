"""Reproduce captured certificate in a new private audit output directory.

Usage: installed_python reproduce.py rerun_02
The named directory must not already exist. Only BASE paths are adapted.
"""
from pathlib import Path
import sys, subprocess, json, hashlib, decimal, datetime

base=Path(__file__).resolve().parent
name=sys.argv[1] if len(sys.argv)==2 else 'rerun_02'
if len(sys.argv)>2 or Path(name).name!=name or name in ('','.', '..'):
    raise SystemExit('Provide one new directory basename inside this audit directory')
run=base/name
assert run.resolve().parent==base.resolve()
run.mkdir(exist_ok=False)
snap=base/'snapshot_20260909_01'
manifest=[]
for rel in ['interval_core_v1.py','certify_vortex_v1.py','complete_certificate_v2.py','multipoles_v1.json','phase_countertest/sphere_extension_bounds.py']:
    data=(snap/rel).read_bytes();source_hash=hashlib.sha256(data).hexdigest()
    if rel in ['certify_vortex_v1.py','complete_certificate_v2.py']:
        old=b"BASE='results/relay001/continuation_013/'"
        assert data.count(old)==1
        data=data.replace(old,('BASE='+repr(run.as_posix()+'/')).encode())
    target=run/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    manifest.append({'path':rel,'source_sha256':source_hash,'run_sha256':hashlib.sha256(data).hexdigest()})
records=[]
for rel in ['phase_countertest/sphere_extension_bounds.py','certify_vortex_v1.py','complete_certificate_v2.py']:
    start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    proc=subprocess.run([sys.executable,str(run/rel)],cwd=run,capture_output=True,text=True,encoding='utf-8')
    (run/(Path(rel).stem+'.stdout.log')).write_text(proc.stdout,encoding='utf-8')
    (run/(Path(rel).stem+'.stderr.log')).write_text(proc.stderr,encoding='utf-8')
    records.append({'script':rel,'start_utc':start,'exit_code':proc.returncode})
    if proc.returncode: raise SystemExit(proc.returncode)
agreement={}
for rel in ['vortex_certificate_v1.json','complete_certificate_v2.json','phase_countertest/sphere_extension_bounds.json']:
    agreement[rel]=(snap/rel).read_bytes()==(run/rel).read_bytes()
    assert agreement[rel],rel
report={'sources':manifest,'runs':records,'byte_agreement':agreement,'python':sys.version,'libmpdec':decimal.__libmpdec_version__}
(run/'REPRODUCTION.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
