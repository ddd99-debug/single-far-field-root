"""Freeze the R002 public archive only after the native main stops.

This never runs Git, changes Goals, or touches any R001 file. Full third-party
papers, protected native payloads, stderr with signed URLs, and unrelated
installation filenames remain local. Publication is the supervisor's later,
explicit single-writer operation.
"""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent
REPO = R.parents[4]
G = R / 'native/generation'
RESULTS = G / 'results/cb2d/CB2D-R001-20261016'
DELIVERY = ROUND / 'delivery'
PUBLIC = {}
MAPPING = []


def digest(data):
    return hashlib.sha256(data).hexdigest()


def remember(path):
    data = path.read_bytes()
    PUBLIC[path.relative_to(REPO).as_posix()] = {
        'bytes': len(data), 'sha256': digest(data),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def copy(source, target):
    data = source.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.read_bytes() != data:
        raise RuntimeError('Existing frozen archive differs; version explicitly: ' + str(target))
    if source != target:
        target.write_bytes(data)
    remember(target)
    MAPPING.append({'source': str(source.relative_to(ROUND)),
                    'publication_path': target.relative_to(REPO).as_posix(), 'sha256': digest(data)})


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    remember(path)


if not (R / 'NATIVE_PROCESS_STOP.json').is_file():
    raise SystemExit('Native main has not stopped; final archive must not race live research.')
if not (RESULTS / 'RESULT.md').is_file():
    raise SystemExit('Native final RESULT.md is missing; preserve partial work before publication.')

DELIVERY.mkdir(parents=True, exist_ok=True)
remember(ROUND / '.gitattributes')
for name in ['TASK.md', 'REVIEW_AND_MATHEMATICAL_START.md', 'SOURCE_MAP.json', 'MANIFEST.json']:
    remember(ROUND / name)
for source in (ROUND / 'input').rglob('*'):
    if source.is_file():
        remember(source)
for source in (G / 'input').rglob('*'):
    if source.is_file():
        copy(source, ROUND / 'input/native' / source.relative_to(G / 'input'))

allowed = {'.md', '.json', '.jsonl', '.mmd', '.sha256', '.py', '.ps1', '.js', '.cjs', '.mjs', '.tex', '.txt'}
for source in sorted(RESULTS.rglob('*')):
    if not source.is_file():
        continue
    rel = source.relative_to(RESULTS)
    exact_local_check = (rel.parent.as_posix() == 'lanes/X1/raw'
                         and rel.name.startswith('check_') and rel.suffix == '.json')
    exact_local_check = exact_local_check or (
        rel.parent.as_posix() == 'lanes/X2/raw'
        and rel.name.startswith('gauge_') and rel.suffix == '.json')
    exact_local_check = exact_local_check or rel.as_posix() == 'reviews/source_scope/raw/L2_INPUT_HASH_AUDIT.json'
    exact_local_check = exact_local_check or rel.as_posix() == 'reviews/source_scope/raw/L2_dispatch_001_return.txt'
    if any(part in {'raw', 'downloads', 'references', 'search', '__pycache__'} for part in rel.parts) and not exact_local_check:
        continue
    if source.name.startswith(('READ_', 'DLMF_')) or source.name == 'INITIAL_READ_RETURN.json':
        # Raw source-read returns can include full historical proofs or external
        # page text. Publish the exact reading ledger and hashes, not those bodies.
        continue
    query_input = 'input' in rel.parts
    if not query_input and (source.name.lower().startswith(('search_', 'web_')) or any(
        marker in source.stem.lower() for marker in ('_raw', '_search_', '_web_')
    )):
        continue
    if source.suffix.lower() in allowed:
        copy(source, ROUND / 'results' / rel)

names = {
    'ACTIVATION_BINDING.json', 'INPUT_VERIFICATION.json', 'RUN_CLOCK.json',
    'GOAL_RESUME_OBSERVATION.json', 'GOAL_PAUSE_RESPONSE.json',
    'MEMORY_CONTINUITY.json', 'NATIVE_MEMORY_RESUME_RESPONSE.json',
    'NATIVE_MAIN_DISPATCH.json', 'NATIVE_MAIN_PROCESS.json', 'NATIVE_MAIN_FINAL.md',
    'NATIVE_PROCESS_STOP.json', 'NATIVE_MODEL_RECEIPTS.json', 'NATIVE_SOURCE_HASHES.json',
    'PRE_RESUME_PROCESS_CHECK.json', 'VERIFIER_PROCESS.json', 'VERIFIER_HEALTH.json',
    'HORIZON_DOCTOR.txt', 'HORIZON_DOCTOR_RECEIPT.json', 'MATHLIB_REVISION_OBSERVATION.json', 'CHILD_MODEL_RECEIPTS.json',
    'ROLE_LIFECYCLE_OBSERVED.json', 'DISPATCH_LEDGER.jsonl', 'SUPERVISOR_DISPATCH_LEDGER.jsonl',
    'DISPATCH_AUDIT.json', 'ISOLATION_AUDIT.json', 'R001_IMMUTABILITY_BASELINE.json',
    'STOP_EVIDENCE.json', 'STOP_EVIDENCE_INITIAL_OBSERVATION.json', 'SUPERVISOR_FINAL_AUDIT.json', 'RUN_ERROR_OBSERVATIONS.json', 'FINAL_PACKET_AUDIT.json',
    'bootstrap.py', 'run_native_resume.py', 'observe_native.py', 'notice_to_main.py', 'publish_research.py',
    'audit_dispatches.py', 'audit_isolation.py', 'remote_readback.py', 'prepare_publication.py', 'brief_status.py', 'acquire_sources.py', 'capture_visible_search_returns.py', 'capture_m004_visible_return.py', 'capture_i_visible_return.py', 'prepare_horizon_dry_run.py', 'reproduce_gauge_certificate.py', 'inspect_stop_state.py', 'verify_final_packet.py'
}
for source in R.iterdir():
    if source.is_file() and (source.name in names or source.name.endswith('_ACTUAL_RETURN.json') or source.name.startswith(('SOURCE_REQUEST_BATCH_', 'GOAL_OBSERVATION_', 'GAUGE_REPRODUCTION_')) and source.suffix in {'.json', '.txt'}):
        remember(source)

for source in sorted((G / 'runtime').glob('*')):
    if not source.is_file() or source.suffix not in {'.md', '.json', '.jsonl'}:
        continue
    if any(word in source.stem.lower() for word in ['_search_', '_web_', '_primary_', '_raw']):
        continue
    if source.name.startswith('M_literature_quantifiers_') or source.name in {
        'M_log_lift_DLMF_004.json', 'RETRO_EXPORT_N1_001.json'
    }:
        # Preserve raw retrieval returns locally and publish their exact hashes,
        # receipts and source-use audits instead of third-party page text.
        continue
    copy(source, R / 'evidence/native_runtime' / source.name)

# R001 memory is referenced, not republished. Keep exact appended R002 bytes.
continuity = json.loads((R / 'MEMORY_CONTINUITY.json').read_text(encoding='utf-8'))
memory_delta = []
for item in continuity['files']:
    source = G / 'memory/cb2d/CB2D-R001-20261016' / item['file']
    data = source.read_bytes()
    if source.suffix == '.jsonl':
        old = data[:item['bytes']]
        if digest(old) != item['sha256']:
            raise RuntimeError('Copied baseline memory prefix changed: ' + item['file'])
        appended = data[item['bytes']:]
        target = R / 'evidence/native_memory_delta' / source.name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(appended)
        remember(target)
        memory_delta.append({'file': source.name, 'baseline_bytes': item['bytes'],
            'baseline_sha256': item['sha256'], 'baseline_commit': 'ce7d35d53c1c7ead4963a728ad03423a3107dbb8',
            'appended_bytes': len(appended), 'appended_sha256': digest(appended)})
    else:
        copy(source, R / 'evidence/native_memory_delta' / source.name)
write_json(R / 'evidence/native_memory_delta/INDEX.json', {'same_problem_id': continuity['same_native_problem_id'], 'channels': memory_delta})

for role in ['generation', 'verification']:
    copy(R / 'native' / role / 'AGENTS.md', R / 'evidence/contracts' / (role + '_AGENTS.md'))
refs = G / 'data/cb2d/CB2D-R001-20261016.refs'
if (R / 'horizon_evidence').is_dir():
    for source in sorted((R / 'horizon_evidence').iterdir()):
        if source.is_file() and source.suffix in {'.json', '.txt', '.md'} and (
            source.name.startswith(('001_', '002_', '003_', '004_')) or
            source.name in {'BINDING.json', 'STATUS.json'}
        ):
            copy(source, R / 'evidence/horizon_preparation' / source.name)
    for relative in ['config.yaml', 'HORIZON_HANDOFF.md', 'TASK_OBJECTIVE.md',
                     '.archon-horizon/tasks/CB2D-R002-no-true-pole.yaml',
                     '.archon-horizon/runs/0001/run.yaml',
                     '.archon-horizon/runs/0001/sessions/0001-system/meta.json',
                     '.archon-horizon/runs/0001/sessions/0001-system/report.md']:
        source = R / 'horizon_dependency' / relative
        if source.is_file():
            copy(source, R / 'evidence/horizon_preparation/native' / relative)
if (refs / 'BASELINE_INDEX.json').is_file():
    copy(refs / 'BASELINE_INDEX.json', R / 'evidence/source_indexes/BASELINE_INDEX.json')
if (refs / 'R002_SOURCE_ADDITIONS.jsonl').is_file():
    copy(refs / 'R002_SOURCE_ADDITIONS.jsonl', R / 'evidence/source_indexes/R002_SOURCE_ADDITIONS.jsonl')
if (G / 'SOURCE_REQUESTS.md').is_file():
    copy(G / 'SOURCE_REQUESTS.md', R / 'evidence/source_indexes/SOURCE_REQUESTS.md')

environment_raw = (R / 'ENVIRONMENT_RECEIPTS.json').read_bytes()
environment = json.loads(environment_raw)
for component in environment.get('components', {}).values():
    status = component.get('status', {})
    if isinstance(status, dict) and 'stdout' in status:
        lines = status['stdout'].splitlines()
        component['status'] = {'returncode': status.get('returncode'), 'dirty': bool(lines),
            'entry_count': len(lines), 'omission': 'Unrelated installed-workspace filenames omitted; full original read-only return stays local.'}
environment['original_receipt_sha256'] = digest(environment_raw)
write_json(R / 'evidence/ENVIRONMENT_PUBLIC.json', environment)
for source in DELIVERY.glob('*.md'):
    remember(source)

version_index = R / 'local_proof_versions/INDEX.jsonl'
if version_index.is_file():
    versions = [json.loads(line) for line in version_index.read_text(encoding='utf-8').splitlines() if line.strip()]
    groups = {}
    for item in versions:
        groups.setdefault(item['source'], set()).add(item['sha256'])
    for item in versions:
        if len(groups[item['source']]) > 1:
            copy(version_index.parent / item['snapshot'], R / 'evidence/observed_proof_versions' / item['snapshot'])
    write_json(R / 'evidence/observed_proof_versions/INDEX.json', {
        'meaning': 'Exact bytes observed during live R002 supervision; these are versions, not independent reviews. Final accepted versions are identified separately.',
        'coverage': 'Observer began at 2026-10-16T06:22:43Z. Earlier changes are not reconstructed. Single-version files are already retained in the final results archive.',
        'versions': versions})

raw_index = []
for source in sorted(R.rglob('*')):
    if not source.is_file() or any(part in {'__pycache__', '.git', '.lake', 'evidence'} for part in source.relative_to(R).parts):
        continue
    data = source.read_bytes()
    raw_index.append({'local_path': source.relative_to(ROUND).as_posix(), 'bytes': len(data), 'sha256': digest(data)})
write_json(DELIVERY / 'LOCAL_EVIDENCE_INDEX.json', {'status': 'PRESERVED_LOCALLY', 'files': raw_index})
write_json(DELIVERY / 'ARTIFACT_MAP.json', {'copies': MAPPING})
write_json(DELIVERY / 'MANIFEST.json', {
    'round': 'CB2D-R002-20261016', 'prepared_at_utc': datetime.now(timezone.utc).isoformat(),
    'input_commit': '8da5b32783817210103ffea8e2ec253fa61604ff',
    'mathematical_baseline': 'ce7d35d53c1c7ead4963a728ad03423a3107dbb8', 'files': PUBLIC.copy(),
    'exclusions': 'Protected payloads, full third-party papers, raw retrieval page text, bulk prior source bodies, full stderr with a signed URL, caches and unrelated private metadata remain local. Their local paths and hashes are indexed. R001 evidence is referenced by fixed commit/path/hash.'})
(R / 'PUBLICATION_PATHS.txt').write_text('\n'.join(sorted(PUBLIC)) + '\n', encoding='utf-8')
print(json.dumps({'files': len(PUBLIC), 'bytes': sum(x['bytes'] for x in PUBLIC.values()),
                  'pathspec': str(R / 'PUBLICATION_PATHS.txt')}, ensure_ascii=False))
