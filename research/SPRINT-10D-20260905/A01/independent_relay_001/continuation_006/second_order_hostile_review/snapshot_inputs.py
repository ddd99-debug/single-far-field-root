from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

here = Path(__file__).resolve().parent
base = here.parent
names = [
    ('root_second_order/FULL_FIRST_ORDER_KERNEL.md', 'AUTHOR_FULL_FIRST_ORDER_KERNEL.md'),
    ('root_second_order/SECOND_ORDER_RESEARCH.md', 'AUTHOR_SECOND_ORDER_RESEARCH.md'),
    ('root_second_order/BASIS_CONVENTION.md', 'AUTHOR_BASIS_CONVENTION.md'),
    ('second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md', 'AUTHOR_SECOND_ORDER_RANGE_AUDIT.md'),
    ('second_order_independent_attack/HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md', 'AUTHOR_HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md'),
    ('second_order_independent_attack/exact_angular_checks.py', 'AUTHOR_exact_angular_checks.py'),
    ('second_order_independent_attack/exact_angular_checks.json', 'AUTHOR_exact_angular_checks.json'),
    ('shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md', 'DEPENDENCY_COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md'),
    ('shape_incidence_continuation/certify_complex_dipole.py', 'DEPENDENCY_certify_complex_dipole.py'),
    ('shape_incidence_continuation/complex_dipole_certificate.json', 'DEPENDENCY_complex_dipole_certificate.json'),
]
records = []
for rel, dest in names:
    source = base / rel
    data = source.read_bytes()
    target = here / dest
    assert not target.exists(), str(target)
    target.write_bytes(data)
    records.append({'source': str(source), 'snapshot': dest, 'bytes': len(data),
                    'sha256': sha256(data).hexdigest()})
(here / 'INPUT_SNAPSHOTS.json').write_text(json.dumps({'recorded_utc': datetime.now(timezone.utc).isoformat(), 'inputs': records}, indent=2)+'\n', encoding='utf-8')
print(json.dumps(records, indent=2))
