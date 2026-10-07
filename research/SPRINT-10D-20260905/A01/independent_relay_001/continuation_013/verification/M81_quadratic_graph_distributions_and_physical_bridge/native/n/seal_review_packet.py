"""Seal only this verifier run's static artifacts; --check writes nothing."""
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parent
excluded={'CHECKSUMS.sha256','log.md'}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted(p for p in root.rglob('*') if p.is_file() and p.relative_to(root).as_posix() not in excluded)
manifest=root/'CHECKSUMS.sha256'
if '--check' not in sys.argv:
    with manifest.open('x',encoding='utf-8',newline='\n') as f:
        for p in files:f.write(digest(p)+'  '+p.relative_to(root).as_posix()+'\n')
listed=[];bad=[]
for line in manifest.read_text(encoding='utf-8').splitlines():
    sha,name=line.split('  ',1)
    p=(root/name).resolve()
    assert p.is_relative_to(root.resolve())
    listed.append(name)
    if not p.is_file() or digest(p)!=sha:bad.append(name)
actual=[p.relative_to(root).as_posix() for p in files]
extra=sorted(set(actual)-set(listed));missing=sorted(set(listed)-set(actual))
assert not bad and not extra and not missing,(bad,extra,missing)
payload=json.loads((root/'verification.json').read_text(encoding='utf-8'))
assert set(payload)=={'verification_report','verdict','repair_hints'}
assert payload['verdict']=='correct' and not payload['verification_report']['critical_errors'] and not payload['verification_report']['gaps'] and payload['repair_hints']==''
print(json.dumps({'current_verifier_static_manifest':'PASS','entries':len(listed),'excluded':sorted(excluded),'bad':bad,'extra':extra,'missing':missing,'verification_json_reloaded':True,'author_inventory_check':'NOT_RERUN; disclosed exit 1 preserved'}))
