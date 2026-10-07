"""Read-only source binding and independent replay into this audit directory."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
from fractions import Fraction
import difflib
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
RELAY = HERE.parents[1]
FILES = [
    'continuation_007/physical_two_jet/PHYSICAL_TWO_JET_EQUIVALENCE.md',
    'continuation_007/physical_two_jet/PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md',
    'continuation_007/physical_two_jet/STATEMENT.md',
    'continuation_007/physical_two_jet/PRIMARY_SOURCE_GROUNDING.md',
    'continuation_007/outer_second_order_block/COMPLETE_PAIRED_BLOCK_AND_TWO_JET.md',
    'continuation_007/outer_second_order_block/certify_outer_m13.py',
    'continuation_007/outer_second_order_block/outer_m13_certificate.json',
    'continuation_007/outer_second_order_block/CERTIFICATE_PROVENANCE.json',
    'continuation_007/outer_second_order_block/SUBMISSION_FREEZE.json',
    'continuation_007/verification/M36_complete_paired_block_two_jet/proof.md',
    'continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
    'continuation_006/shape_incidence_continuation/certify_complex_dipole.py',
    'continuation_006/shape_incidence_continuation/complex_dipole_certificate.json',
    'continuation_006/shape_incidence_continuation/FAR_FIELD_TOPOLOGY_ADDENDUM.md',
    'continuation_006/shape_incidence_continuation/SOURCE_ACCESS_SUPPLEMENT.md',
    'continuation_006/shape_incidence_continuation/SOURCE_ACCESS_UTF8_20260908.json',
]
started = datetime.now(timezone.utc).isoformat()
records = []
snap = HERE / 'snapshots'
snap.mkdir(exist_ok=True)
for i, relative in enumerate(FILES):
    p = RELAY / relative
    b = p.read_bytes()
    target = snap / f'{i:02d}_{p.name}'
    if target.exists():
        assert target.read_bytes() == b, 'Refusing to alter a prior snapshot'
    else:
        target.write_bytes(b)
    records.append({'source': str(p), 'relative_to_relay': relative,
                    'bytes': len(b), 'sha256': sha256(b).hexdigest(),
                    'snapshot': str(target.relative_to(HERE))})
expected = [
    'a2d8bc8548107a40d7acb262ce265726aede51a8af89a207b5d71ab83fc439f4',
    'f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69',
    'b347891dc074bef86b5a6176f0eb63058f946cfc406c1b89f97beb63b6707293']
assert [r['sha256'] for r in records[:3]] == expected
a = (RELAY / FILES[0]).read_text(encoding='utf-8')
b = (RELAY / FILES[1]).read_text(encoding='utf-8')
diff = ''.join(difflib.unified_diff(a.splitlines(True), b.splitlines(True),
                                    fromfile='original_LF', tofile='frozen_LF'))
(HERE / 'ORIGINAL_TO_FROZEN_NORMALIZED.diff').write_text(diff, encoding='utf-8')
source = RELAY / FILES[5]
destination = HERE / 'outer_m13_replay.json'
assert not destination.exists(), 'Use a new directory for a new replay'
command = [sys.executable, str(source), '--output', str(destination)]
run = subprocess.run(command, capture_output=True)
(HERE / 'REPLAY.stdout.txt').write_bytes(run.stdout)
(HERE / 'REPLAY.stderr.txt').write_bytes(run.stderr)
original = json.loads((RELAY / FILES[6]).read_text(encoding='utf-8'))
replayed = json.loads(destination.read_text(encoding='utf-8')) if destination.exists() else None
row_records = []
if replayed is not None:
    for block in replayed['blocks']:
        assert block['dimension'] == 64
        assert block['last_index'] - block['first_index'] == 126
        rows = block['inverse_row_sum_enclosures']
        assert len(rows) == 64
        bounds = []
        for value in rows:
            center, radius = value.strip('[]').split(' +/- ')
            upper = Fraction(center) + Fraction(radius)
            assert upper < 1000
            bounds.append(upper)
        row_records.append({'first_index': block['first_index'], 'rows_checked':len(rows),
                            'maximum_upper_bound_below': 5 if max(bounds)<5 else 1000})
    assert replayed['precision_bits'] == 768
    assert [v['first_index'] for v in replayed['blocks']] == [3, 4]
    assert [v['last_index'] for v in replayed['blocks']] == [129, 130]
    for key in ('root_a', 'root_b'):
        data = replayed[key]
        left, right = Fraction(data['left']), Fraction(data['right'])
        initial = list(map(Fraction, data['initial_rational_bracket']))
        assert initial[0] <= left < right <= initial[1]
        assert right-left == (initial[1]-initial[0])/2**320
record = {'started_at_utc': started, 'completed_at_utc': datetime.now(timezone.utc).isoformat(),
          'interpreter': sys.executable, 'command': command, 'exit_code': run.returncode,
          'parsed_json_exact_equality': original == replayed,
          'all_saved_rows_checked_as_exact_decimal_rationals': row_records,
          'sources': records,
          'scope': 'Local arithmetic replay and full mathematical hostile read; no native request.'}
(HERE / 'RECORD_AND_REPLAY.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
assert run.returncode == 0 and original == replayed
print(json.dumps({k:v for k,v in record.items() if k != 'sources'}, indent=2))
