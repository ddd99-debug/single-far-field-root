"""One-time metadata checks and SHA seal; no further mathematical calculation."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, sys, flint
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parent
source_records=[]
for manifest_name in ['READ_MANIFEST.json','C006_MANIFEST.json']:
    records=json.loads((root/manifest_name).read_text(encoding='utf-8-sig'))
    for record in records:
        p=root/'snapshot'/record['path']
        b=p.read_bytes()
        assert len(b)==record['bytes']
        assert sha256(b).hexdigest()==record['sha256']
        source_records.append(record)
scan=json.loads((root/'RESCALED_DEFECT_SCAN.json').read_text(encoding='utf-8'))
analysis=json.loads((root/'SCAN_ANALYSIS.json').read_text(encoding='utf-8'))
assert analysis['source_sha256']==sha256((root/'RESCALED_DEFECT_SCAN.json').read_bytes()).hexdigest()
assert len(scan['rows'])==699 and len(scan['ratios'])==599
assert [r['l'] for r in analysis['negative_Q_rows']]==[560]
assert scan['assertions_passed'] and not scan['all_degree_asymptotic_proved']
assert not (root/'UNUSED_OUTPUT.json').exists()
for p in root.glob('*.json'):
    json.loads(p.read_text(encoding='utf-8-sig'))
qa={
 'sealed_utc':datetime.now(timezone.utc).isoformat(),
 'verified_retained_source_files':len(source_records),
 'source_capture_is_atomic_freeze':False,
 'python_version':sys.version,
 'python_flint_version':getattr(flint,'__version__','unavailable'),
 'mathematical_solver_executions':1,
 'finite_modes_enclosed':699,
 'two_step_ratios_enclosed':599,
 'negative_signed_Q_indices':[560],
 'all_publication_or_native_actions_performed':False,
 'new_root_radial_homogeneous_exploration_used_as_dependency':False,
 'verification_scope':'Checksum, JSON, count, retained-evidence and source-preservation checks only. The report is new analyst mathematics, not a fresh native verdict.'
}
(root/'SEAL_QA.json').write_text(json.dumps(qa,indent=2)+'\n',encoding='utf-8')
hashes=[]
for p in sorted(root.rglob('*')):
    if p.is_file() and p.name!='CHECKSUMS.sha256':
        hashes.append(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}')
(root/'CHECKSUMS.sha256').write_text('\n'.join(hashes)+'\n',encoding='utf-8')
for name in ['ANALYTIC_REPORT.md','NEXT_NATIVE_INPUT.md','RESCALED_DEFECT_SCAN.json','SCAN_ANALYSIS.json','CHECKSUMS.sha256']:
    p=root/name
    print(json.dumps({'path':str(p),'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()}))
print(json.dumps({'sealed_files_excluding_checksum':len(hashes),'source_files_verified':len(source_records),'scope':'CHECKPOINT'}))
