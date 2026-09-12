from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
checks=[]
for folder in ['phase_002_complex_dipole','phase_003','phase_004','phase_005']:
    d=p.parent/folder
    manifest=d/'CHECKSUMS.sha256'
    if not manifest.exists():
        checks.append({'folder':folder,'manifest':'absent, not inferred'});continue
    count=0
    for line in manifest.read_bytes().decode('utf-8-sig').splitlines():
        if not line.strip():continue
        sha,name=line.split(None,1);name=name.lstrip('* ').strip()
        target=d/name
        if '..' in Path(name).parts or Path(name).is_absolute():raise ValueError(name)
        assert digest(target)==sha.lower(),str(target)
        count+=1
    checks.append({'folder':folder,'checked':count,'unchanged':True,'manifest_sha256':digest(manifest)})
req=json.loads((p/'req1.json').read_bytes())
assert req['statement'].encode()==(p/'S.md').read_bytes()
assert req['proof'].encode()==(p/'P.md').read_bytes()
core=json.loads((p/'core.json').read_bytes())
assert core['all_assertions_passed']
report={'frozen_checks':checks,'exact_statement_request_bytes':True,'exact_proof_request_bytes':True,'fresh_core_all_assertions_passed':True,'scope':'integrity and exact request binding, not a theorem or a new numerical spectral certificate'}
(p/'check.json').write_bytes(json.dumps(report,indent=2).encode())
print(json.dumps(report))
