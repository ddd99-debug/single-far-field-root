from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
out=Path(__file__).resolve().parent
assert out.name=='completed_transfer_interface'
assert not (out/'FREEZE_MANIFEST.json').exists(), 'Write-once freeze'
assert not (out/'CHECKSUMS.sha256').exists(), 'Write-once freeze'
sha=lambda b:hashlib.sha256(b).hexdigest()
result=json.loads((out/'exact_kernel_checks.json').read_text(encoding='utf-8'))
assert result['total']==121
assert result['status']=='all finite normalization checks passed'
assert result['native_request'] is False
now=datetime.now(timezone.utc).isoformat()
files=[]
for p in sorted(out.rglob('*')):
    if p.is_file():
        data=p.read_bytes()
        files.append(dict(path=p.relative_to(out).as_posix(),bytes=len(data),sha256=sha(data)))
manifest=dict(
    schema='completed_sector_transfer_interface_v1',frozen_at=now,
    author='/root/azimuthal_audit',main='COMPLETED_SECTOR_TRANSFER.md',
    statement='STATEMENT.md',derivative_companion='DERIVATIVE_COROLLARY.md',
    native_verification_by_worker=False,original_goal='UNRESOLVED',
    exact_check=dict(program='exact_kernel_checks.py',output='exact_kernel_checks.json',runs=1,exit_code=0,arithmetic='Python integers and Fraction',identities=121,scope='Finite normalization cross-check, not a replacement for the all-tail proof'),
    mathematical_dependencies='All beta, projection, kernel, resolvent and contour calculations used in the interface are proved in the main file. Actual-factor zero-free/logarithmic-derivative hypotheses remain explicit and must be supplied for an application.',
    conclusions=[
        'Uniform fixed-complex-disk pure-exponential multiplier 1+O(1/t) in a positive-real-part sector',
        'Full translated resolvent estimates under explicit global sublinear and larger-sector hypotheses',
        'Exact completed-product analytic-multiplier identity and uniform relative transfer',
        'Global both-sign completed E_sigma upper bound without zero-free assumptions',
        'All fixed derivatives of the normalized relative remainder on a smaller sector',
    ],
    not_claimed=['Ideal cubic Watson hypotheses','Actual standing-to-carrier representation','Actual D/Q asymptotics','Final completed two-radius/# contrast','Original obstacle uniqueness'],
    files=files,
)
(out/'FREEZE_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
paths=sorted(p for p in out.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
checksums=''.join(sha(p.read_bytes())+'  '+p.relative_to(out).as_posix()+'\n' for p in paths)
(out/'CHECKSUMS.sha256').write_text(checksums,encoding='utf-8',newline='\n')
for line in checksums.splitlines():
    expected,name=line.split('  ',1)
    assert sha((out/name).read_bytes())==expected
print(json.dumps(dict(frozen_at=now,files=len(paths)+1,hashes={name:sha((out/name).read_bytes()) for name in ['COMPLETED_SECTOR_TRANSFER.md','STATEMENT.md','DERIVATIVE_COROLLARY.md','exact_kernel_checks.py','exact_kernel_checks.json','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}),ensure_ascii=False,indent=2))
