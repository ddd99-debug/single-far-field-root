from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");P=A/'publication'
p=P/'archive_nonmodel_002.py';orig=p.read_bytes()
backup=P/'archive_nonmodel_002_before_extension_002.py'
assert not backup.exists();backup.write_bytes(orig)
s=orig.decode('utf8')
needle="    # C157 exact new artifacts; no private transcript or reasoning export."
extra="""    # Additional exact C157 carrying checks and complete-box result.
    if name in ('LEBESGUE24_001.json','WEIGHTED_KERNEL_CHECK_003.json',
                'CHEBYSHEV_CONTOUR_CONSTANTS_001.json','FULL_BOX_POINT_DOMAIN_CHECK_007.json',
                'PHYSICAL_POINT_KERNEL_CHECK_006.json','RESUME_ONGOING.json'):
        return True
    if re.fullmatch(r'FULL_BOX_CERTIFICATE_[0-9]+\\.json',name):
        return True

"""
assert needle in s;s=s.replace(needle,extra+needle)
needle2="    add('archiver/archive_nonmodel_002.py',Path(__file__))"
extra2="""    for name in ('native_controller_001.py','native_controller_002.py'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime_code/'+name,p)
    for p in sorted(PUB.glob('ARCHIVER_C157_EXTENSION_*.json')):
        add('archiver/'+p.name,p)

"""
assert needle2 in s;s=s.replace(needle2,extra2+needle2)
compile(s,str(p),'exec');p.write_text(s,encoding='utf8')
record={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','original_sha256':hashlib.sha256(orig).hexdigest(),'new_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'original_bytes_preserved':backup.name,'scope':'Explicit C157 exact carrying checks, complete-box certificate and actual controllers added. No remote write, no other task material.'}
(P/'ARCHIVER_C157_EXTENSION_002.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record))
