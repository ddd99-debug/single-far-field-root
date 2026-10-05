"""Literal adaptation of the existing finite entry; no new platform or model test."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess, sys
A = Path(__file__).resolve().parents[1]
R = A.parent
OLD = R / 'continuation_112'
rows = []
for name in ('initialize_stage.py', 'read_native_state.py', 'check_readonly_health.py', 'snapshot_remote.py', 'control_existing_owner.py'):
    source = OLD / 'runtime' / name
    raw = source.read_bytes()
    content = raw.decode('utf-8')
    content = content.replace('C112', 'C113').replace('c112', 'c113').replace('T017', 'T018')
    content = content.replace('2026-10-05T00:49:14+00:00', '2026-10-05T04:33:00+00:00')
    content = content.replace('857275ddc587476f7c5d1e0b0cca7c0084ee7902', 'eac923c9d14d15485c5b3537ae128502d3cd7ca2')
    if name == 'initialize_stage.py':
        content = content.replace('C113_ACTUAL_CHART_RENEWAL_AND_PROTECTED_CONTINUATION_TASK.md', 'C113_JOINT_ZERO_CONTROL_TUBE_CERTIFICATION_TASK.md')
        content = content.replace('cbaa32ae53820cfde99cb9facde4fa1bc324070b', '857275ddc587476f7c5d1e0b0cca7c0084ee7902')
        content = content.replace("'automatic_C113':False", "'automatic_C114':False")
        content = content.replace('No automatic C113.', 'No automatic C114.')
        content = content.replace('New actual full augmented chart on the positive C111 phase; eliminate controls in that chart, compare frozen old coverage, and pay cumulative analytic/geometry budgets. No forbidden fresh or memory retry.', 'Joint full augmented wall and c/t=0 on one actual candidate tube; compare full finite feedback and old anchor inverse plus independently paid new-region perturbation. Preserve full off-zero physics and cumulative analytic/geometry costs. No forbidden fresh or memory retry.')
    if name == 'control_existing_owner.py':
        content = content.replace("'prior_problem_id':'c018_topology/T016'", "'prior_problem_id':'c018_topology/T017'")
    destination = A / 'runtime' / name
    assert not destination.exists()
    destination.write_text(content, encoding='utf-8')
    rows.append({'source': str(source), 'source_sha256': hashlib.sha256(raw).hexdigest(),
                 'destination': str(destination), 'adapted_sha256': hashlib.sha256(destination.read_bytes()).hexdigest(),
                 'changes': 'stage, input, baseline, registration and common T0 literals only'})
(A / 'runtime/ENTRY_ADAPTATION.json').write_text(json.dumps({'utc': datetime.now(timezone.utc).isoformat(), 'rows': rows, 'old_files_modified': False, 'configuration_service_permission_changes': 0}, indent=2) + '\n', encoding='utf-8')
subprocess.run([sys.executable, '-B', '-X', 'utf8', str(A / 'runtime/initialize_stage.py')], check=True)
