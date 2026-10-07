"""Bind the actually staged C095 bytes; no certificate or mathematical replay."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess

here = Path(__file__).resolve().parent
stage = here.parents[1]
repo = stage.parents[4]
boundary = json.loads((stage / 'BOUNDARY.json').read_bytes())
native = Path(boundary['native_workspace'])
frozen = boundary['C095_frozen']
rows, manifests = [], []
for name in ('INPUT_MANIFEST.json', 'INPUT_MANIFEST_SUPPLEMENT_001.json'):
    raw = (stage / name).read_bytes()
    data = json.loads(raw)
    manifests.append({'file': name, 'sha256': hashlib.sha256(raw).hexdigest()})
    for row in data['entries']:
        is_supplement = name == 'INPUT_MANIFEST_SUPPLEMENT_001.json'
        historical = row['source_commit'] if is_supplement else row.get('historical_source_commit')
        if historical != frozen:
            continue
        if is_supplement:
            assert row['same_bytes_at_baseline'] == boundary['baseline']
        else:
            assert row['source_commit'] == boundary['baseline']
            assert row['local_equals_frozen'] is True
        staged = (native / row['staged_path']).read_bytes()
        local = (repo / row['source_repo_path']).read_bytes()
        assert staged == local and len(staged) == row['bytes']
        assert hashlib.sha256(staged).hexdigest() == row['sha256']
        for commit in (frozen, boundary['baseline']):
            result = subprocess.run(['git', 'show', commit + ':' + row['source_repo_path']],
                                    cwd=repo, capture_output=True, check=True)
            assert result.stdout == staged
        rows.append(dict(row))
assert len(rows) == 28
assert len({row['source_repo_path'] for row in rows}) == len(rows)
target = stage / 'C095_DEPENDENCY_BINDING.json'
assert not target.exists()
target.write_text(json.dumps({
    'schema': 'c105-directed-c095-dependency-binding-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'baseline': boundary['baseline'], 'C095_frozen': frozen,
    'manifests': manifests, 'files': rows,
    'current_staged_and_original_bytes_equal': True,
    'certificate_replayed': False, 'new_mathematical_acceptance': False,
    'scope': 'Exact old complete-section, full inverse and certificate premises '
             'are reused only as expressly stated. Bytes do not transfer a '
             'multi-component candidate to the CB/SC targets.'}, indent=2) + '\n',
    encoding='utf-8', newline='\n')
target = stage / 'TARGET_CONTRACT.md'
assert not target.exists()
target.write_text(f'''# C105 unchanged targets and actual finite boundary

The unchanged topology Goal objective is CURRENT_GOAL_OBJECTIVE.md. CB and SC
remain UNRESOLVED. The preassigned k,d, coefficient-one plane, all sound-soft
walls, each complete connected exterior, outgoing scattered field and full
complex far field remain required. CB requires connected material and the
entire boundary connected. SC requires simply connected material and connected
complete exterior. The axial nested analytic ball-like construction is a
selected route, not a reduction of either full target class.

This phase studies the SAME actual augmented selected section and its real
c_sec/t normalization, full-tail parameter regularity and exact zero-control
branch. A positive auxiliary affine-input state is not an original-plane
counterexample. G1 local branch completion and G2 new terminal protection are
separate outcomes. Endpoint determinant signs are not a simple-root premise;
per-step analyticity is not analytic-limit evidence. Old scope remains frozen.

Same Goal/native {boundary['same_goal_native']}; old Goal {boundary['old_goal']}
stays paused. Baseline {boundary['baseline']}; C095 source {frozen}.
No new Goal, lead or platform. Objective, creation time and historical counters
remain preserved. Actual lifecycle operations require supported readbacks.

T0 {boundary['T0']}; 90-minute checkpoint {boundary['first_math_checkpoint_utc']};
four-hour decision {boundary['four_hour_decision_utc']}; stop new exploration
{boundary['stop_new_exploration_utc']}; hard end {boundary['hard_deadline_utc']}.
At least final three hours reserved for review and closeout, with no minimum
duration or spending. At most three authors and two independent nonauthors,
native peak four including lead. Existing requested Astra/ultra remains;
backend execution identity UNKNOWN. No new floating scattering, MFS, numeric
continuation, optimization, scan, large interval sweep, installs or model tests.

Only continuation_105 additions use the established private PR91/Issue89 flow
and immutable byte readback. C064, divergent local HEAD/index, C095, all old
evidence and canonical stay unchanged. No public release, expert contact,
account change, quota purchase, database edit, PR merge or automatic C106.
Archive and CI outcomes do not promote mathematics or complete CB/SC.
''', encoding='utf-8', newline='\n')
print(json.dumps({'directed_C095_files_bound': len(rows), 'requests': 0,
                  'certificate_replayed': False}))
