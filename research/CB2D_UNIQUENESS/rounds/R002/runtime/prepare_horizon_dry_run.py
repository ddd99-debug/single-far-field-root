"""Prepare a native, isolated R002 dependency dry run; never launch a model."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
H = R / 'horizon_dependency'
E = R / 'horizon_evidence'
G = R / 'native/generation'
SOURCE = G / 'results/cb2d/CB2D-R001-20261016/HORIZON_HANDOFF.md'
WSL_ROOT = '/mnt/g/CB2D-R001-20261016/research/CB2D_UNIQUENESS/rounds/R002/runtime/horizon_dependency'
CLI = '/home/ddd/.local/bin/horizon'
TASK = 'CB2D-R002-no-true-pole'


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def run(label, args):
    command = ['wsl.exe', '-d', 'Ubuntu-24.04', '--', CLI, '--root', WSL_ROOT] + args
    request = {'saved_before_call_utc': now(), 'label': label, 'command': command,
               'workspace': str(H), 'model_launch_authorized_by_this_request': False,
               'same_native_problem_id': 'cb2d/CB2D-R001-20261016',
               'same_research_RUN_ID': '01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'}
    request_path = E / (label + '_REQUEST.json')
    write_json(request_path, request)
    result = subprocess.run(command, cwd=H, capture_output=True, timeout=90)
    (E / (label + '_STDOUT.txt')).write_bytes(result.stdout)
    (E / (label + '_STDERR.txt')).write_bytes(result.stderr)
    receipt = {'finished_at_utc': now(), 'returncode': result.returncode,
               'request_sha256': sha(request_path.read_bytes()),
               'stdout_sha256': sha(result.stdout), 'stderr_sha256': sha(result.stderr),
               'model_launched': False}
    write_json(E / (label + '_RECEIPT.json'), receipt)
    print(json.dumps({'label': label, 'returncode': result.returncode,
                      'stdout_bytes': len(result.stdout), 'stderr_bytes': len(result.stderr)}, ensure_ascii=False), flush=True)
    if result.returncode:
        raise SystemExit('Native preparation failed; inspect its saved actual return, do not bypass it.')


if E.exists():
    raise SystemExit('Existing native preparation evidence: inspect/reuse it; do not create a duplicate task.')
assert SOURCE.is_file()
assert H.resolve().is_relative_to(R.parent.resolve())
H.mkdir(parents=True, exist_ok=False)
E.mkdir()
handoff = SOURCE.read_bytes()
(H / 'HORIZON_HANDOFF.md').write_bytes(handoff)
write_json(E / 'BINDING.json', {
    'created_at_utc': now(), 'purpose': 'Native dry-run workbench for one dependency of the existing CB2D project, not a replacement research project/main/Goal.',
    'round': 'CB2D-R002-20261016', 'task_id': TASK,
    'RUN_ID': '01a142a8-a0ec-7a13-bc4a-d08725f2f8cf',
    'ACTIVATION_ID': '01a14344-85b3-7632-b0d4-e34dab958782',
    'goal_thread_id': '01a142a2-c65a-7932-8fcb-cc05c5f7674b',
    'T0_utc': '2026-10-16T05:45:52Z', 'HARD_END_utc': '2026-10-16T11:45:52Z',
    'handoff_source': str(SOURCE), 'handoff_sha256': sha(handoff),
    'old_Horizon_workspace_mutations': [], 'model_launches': []})

(H / 'config.yaml').write_text('''workspace:
  name: CB2D-R002-dependency
  state_dir: .archon-horizon
  rounds: 1
  horizon_agent:
    harness: codex-frontier-safe
  scheduler:
    max_parallel_sessions: 1
  delegation:
    allow_launch_tasks: false
    allow_launch_runs: false
    max_parallel_sessions: 0
external_libraries:
  - name: mathlib
    path: /mnt/g/AI4Math/horizon-conjecture-lab/.lake/packages/mathlib
    rev: 85e3a25e006c35636f0e53b0e9296caca2685bc0
harnesses:
  codex-frontier-safe:
    kind: codex
    model: gpt-6-astra
    options:
      effort: ultra
      sandbox: workspace-write
      bypass_sandbox: false
      inbox_hooks: false
      max_retries: 0
github:
  enabled: false
projects:
  CB2DDependency:
    path: .
    type: lean
    depends_on: [mathlib]
    blueprint:
      path: blueprint/src
    build:
      command: python3 build_lean.py
    write_paths: [CB2DNoPole.lean, AxiomAudit.lean]
''', encoding='utf-8')

objective = '''Prepare and, only after a separate capacity-approved native launch, formalize the exact minimal dependency in HORIZON_HANDOFF.md: for rho>0 and integer m>=1, holomorphic h,g on the complex disk with h(0) nonzero and g nowhere zero cannot satisfy exp(h(z)/z^m)=g(z) throughout the punctured disk. The current request is dry-run only. This is part of existing CB2D R002, not the original full uniqueness theorem. Preserve exact hypotheses; no sorry, admit, opaque target assumption, source substitution, counterexample search or whole-problem verifier. Require compiled Lean, explicit imports, axiom audit and native fresh-context review before any formal verification label. No external workspace, dependency checkout, Goal, service, installation, Git publication or account mutation. No child/task/run delegation is authorized. Use only gpt-6-astra/ultra if later explicitly launched within the real four-slot round capacity. The same R002 hard end is 2026-10-16T11:45:52Z; a later formal attempt is at most 45 minutes including checks. Old Horizon workspaces are read-only. Dependency build isolation must be checked before any model launch; the build adapter is deliberately not created by this dry-run request.'''
(H / 'TASK_OBJECTIVE.md').write_text(objective + '\n', encoding='utf-8')
run('001_NATIVE_INIT', ['init', '--update', '--json'])
run('002_NATIVE_TASK_ADD', ['task', 'add', '--id', TASK, '--project', 'CB2DDependency',
    '--title', 'R002 scoped dependency: no true pole under holomorphic exponential identity',
    '--objective', objective, '--file', 'CB2DNoPole.lean', '--file', 'AxiomAudit.lean',
    '--author', 'R002-supervisor-on-user-authorization', '--json'])
run('003_NATIVE_DRY_RUN', ['run', TASK, '--rounds', '1', '--dry-run', '--no-dashboard', '--json'])
run('004_NATIVE_PERMISSIONS', ['permissions', '--json'])
write_json(E / 'STATUS.json', {'observed_at_utc': now(), 'native_dry_run_completed': True,
    'model_launched': False, 'Lean_build_started': False, 'formalization': 'NOT_COVERED',
    'reason': 'Preparation only. All four mathematical slots are still occupied; model execution and an isolated build adapter remain pending.',
    'old_workspace_mutations': [], 'new_Goals': []})
