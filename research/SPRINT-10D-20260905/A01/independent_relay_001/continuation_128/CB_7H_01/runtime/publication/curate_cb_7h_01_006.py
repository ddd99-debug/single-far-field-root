"""Exact additive curation through existing privacy/publication guards.

Requires actual completion, supported pause, final root reading/adjudication.
No approval or remote mutation is performed merely by importing this file.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json
from cb_7h_01_contract import privacy_guard

H = Path(__file__).resolve().parent
B = H.parents[1]
R = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
REPO = Path('G:/RH_A01_20260908_001/publication')
BASE = '821773b2f62ab669a6ceef19759acc3b1618e1f9'
bound = json.loads((B / 'SESSION_BINDING.json').read_bytes()) | json.loads((B / 'ARCHIVE_BOUNDARY_LINK.json').read_bytes())
N = Path(bound['native_results'])
E = B / 'runtime/app_native_execution_001'
spec = importlib.util.spec_from_file_location('existing_private_guard', R / '.runtime/c064_publication_001/publish_c064.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda f: json.loads(f.read_bytes())

def save(f, obj):
    assert not f.exists(), str(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')

def check(f, raw):
    raw.decode('utf-8')
    assert b'\0' not in raw and len(raw) <= 1000000, str(f)
    privacy_guard(p, f, raw)

def copy(src, dest):
    raw = src.read_bytes()
    check(dest, raw)
    if dest.exists():
        assert dest.read_bytes() == raw, 'Existing partial exact archive differs: ' + str(dest)
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
    assert dest.read_bytes() == raw
    return {'source': str(src), 'archive': dest.relative_to(B).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)}

assert not (H / 'ALLOWLIST.json').exists()
actual_turn = load(E / 'MATH_COMPLETED_READBACK.json')
assert actual_turn['thread']['id'] == bound['same_goal_native']
assert actual_turn['latestTurn']['status'] == 'completed'
assert actual_turn['latestTurn'].get('error') is None
completion = load(B / 'ROOT_NATIVE_STAGE_COMPLETION.json')
assert completion['native_thread_id'] == bound['same_goal_native']
assert completion['latest_mathematical_turn_status'] == 'completed'
assert completion['all_current_stage_owned_roles_closed'] is True
assert completion['supported_same_topology_Goal_status'] == 'paused'
assert completion['old_Goal_unchanged_paused'] is True
root = load(B / 'ROOT_ADJUDICATION.json')
assert root['reviewed_by'] == 'root_adjudicator' and root['canonical_write'] is False
for key in ('source_privacy_reviewed', 'complete_evidence_and_failure_history_reviewed', 'minimal_historical_dependencies_reviewed', 'scope_and_prior_contribution_corrections_read'):
    assert root[key] is True, key
manifest = load(H / 'ROOT_FINAL_MANIFEST.json')
assert manifest['baseline'] == BASE

included, local = [], []
declared_local = {}
native_prefix = 'results/c018_topology/T033/'
inventory_raw = (N / 'LOCAL_ONLY_INVENTORY_002.json').read_bytes()
ready = load(N / 'FINAL_READY.json')
ready_inventory = next(v for v in ready['hashes'] if v['path']=='LOCAL_ONLY_INVENTORY_002.json')
assert sha(inventory_raw)==ready_inventory['sha256']
inventory = json.loads(inventory_raw)
assert inventory['supersedes_for_archive']=='LOCAL_ONLY_INVENTORY_001.json retained unchanged'
assert len(inventory['files'])==ready['local_only_file_count']
old_inventory=load(N / 'LOCAL_ONLY_INVENTORY_001.json')
old_rows=old_inventory.get('files',old_inventory.get('entries'))
assert isinstance(old_rows,list)
by_name={r['path']:r for r in inventory['files']}
assert len(by_name)==len(inventory['files'])
for r in old_rows:
    assert r['path'] in by_name
    assert by_name[r['path']]['bytes']==r['bytes'] and by_name[r['path']]['sha256']==r['sha256']
# Normalize the final native-relative schema for the existing exact verifier.
normalized=[]
for r in inventory['files']:
    rel=Path(r['path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    normalized.append({'path':native_prefix+rel.as_posix(),'bytes':r['bytes'],'sha256':r['sha256'],'reason':r['reason']})
inventory=normalized
if isinstance(inventory, dict) and 'entries' in inventory:
    # T033 actual final schema: root-relative paths and an explicit exclusion count.
    # Keep the original declaration bytes and every listed exclusion; no zero-body assertion.
    assert inventory['root'] == native_prefix.rstrip('/')
    assert isinstance(inventory['entries'], list)
    assert inventory['count'] == len(inventory['entries'])
    actual_names = [row['path'] for row in inventory['entries']]
    assert len(actual_names) == len(set(actual_names))
    # This stage has different actual source retrievals. Bind every declared row
    # and independently exclude all raw corpus/log/cache folders below.
    assert all(isinstance(name, str) for name in actual_names)
    declared_rows = []
    for row in inventory['entries']:
        rel = Path(row['path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        declared_rows.append({'path': native_prefix + rel.as_posix(),
                              'bytes': row['bytes'], 'sha256': row['sha256'],
                              'reason': row['reason']})
elif isinstance(inventory, dict):
    # Read the actual frozen current schema instead of treating its keys as rows.
    assert isinstance(inventory.get('files'), list)
    assert inventory.get('lead_new_local_only_files') == []
    assert inventory.get('public_full_bodies_saved') == 0
    assert isinstance(inventory.get('declarations'), list)
    for entry in inventory['declarations']:
        declaration = (N / entry['path']).resolve()
        assert declaration.is_relative_to(N.resolve()) and declaration.is_file()
        declaration_raw = declaration.read_bytes()
        assert len(declaration_raw) == entry['bytes'] and sha(declaration_raw) == entry['sha256']
        assert entry['declared_files'] == []
    declared_rows = inventory['files']
else:
    assert isinstance(inventory, list)
    declared_rows = inventory
for declared in declared_rows:
    assert declared['path'].startswith(native_prefix), declared['path']
    relative = declared['path'][len(native_prefix):]
    file = (N / relative).resolve()
    assert file.is_relative_to(N.resolve()) and file.is_file()
    contents = file.read_bytes()
    assert len(contents) == declared['bytes'] and sha(contents) == declared['sha256'], relative
    declared_local[relative] = declared
approved_streams = set(manifest.get('approved_semantic_jsonl_paths', []))
assert not (approved_streams & set(declared_local)), 'Declared LOCAL_ONLY stream cannot be promoted'
assert all(not any(x.lower() in {'sources','logs','downloads','local_only', 'public_local_only','__pycache__'} for x in Path(name).parts) for name in approved_streams)
extensions = {'.md', '.mmd', '.json', '.txt', '.py', '.ps1', '.js', '.mjs', '.cjs', '.tex', '.sha256', '.diff', '.csv'}
for src in sorted(N.rglob('*')):
    if not src.is_file():
        continue
    rel = src.relative_to(N)
    raw, why = src.read_bytes(), None
    dest = B / 'topology_T033' / rel
    if rel.as_posix() in declared_local:
        why = 'Author explicitly marked LOCAL_ONLY; exact original inventory hash/length verified.'
    elif any(x.lower() in {'sources', 'logs', 'downloads', '__pycache__', 'rendered', 'local_only', 'public_local_only'} for x in rel.parts):
        why = 'Raw stream/cache/retrieved corpus LOCAL_ONLY regardless of extension.'
    elif src.suffix.lower() == '.log':
        assert len(raw) < 20000, str(src)
        dest = dest.with_name(dest.name + '.txt')
    elif src.suffix.lower() == '.jsonl':
        if rel.as_posix() in manifest.get('approved_semantic_jsonl_paths', []):
            dest = dest.with_name(dest.name + '.txt')
        else:
            why = 'Raw read/model event stream LOCAL_ONLY; exact digests and semantic source-range records retained separately.'
    elif rel.as_posix() in declared_local:
        why = 'Author explicitly marked LOCAL_ONLY; exact original inventory hash/length verified.'
    elif 'sources' in rel.parts:
        why = 'Raw retrieved literature/source corpus LOCAL_ONLY; actual failure receipt is separately retained in execution_evidence.'
    elif 'records' in rel.parts and src.name not in manifest['approved_native_record_names']:
        why = 'Raw source/tool read capture LOCAL_ONLY, with binding/ranges retained separately.'
    elif any(x.lower() in {'logs', 'downloads', '__pycache__', 'rendered', 'local_only', 'public_local_only'} for x in rel.parts):
        why = 'Raw stream/cache/retrieved corpus LOCAL_ONLY.'
    elif src.suffix.lower() not in extensions:
        why = 'Uncurated binary/configuration/stream LOCAL_ONLY.'
    else:
        try:
            check(dest, raw)
        except (AssertionError, ValueError, UnicodeDecodeError) as error:
            why = 'Unchanged private-field/UTF-8 guard: ' + str(error)
    if why:
        local.append({'native_relative': rel.as_posix(), 'bytes': len(raw), 'sha256': sha(raw), 'reason': why})
        continue
    if src.suffix.lower() == '.json':
        try:
            json.loads(raw)
        except (ValueError, UnicodeDecodeError):
            assert len(raw) == 0 or src.name.lower().endswith(('stdout.json', 'stderr.json')), str(src)
            dest = dest.with_name(dest.name + '.txt')
    included.append(copy(src, dest))

for name in manifest['owner_receipts']:
    src = E / name
    assert src.is_file() and src.resolve().is_relative_to(E.resolve()), name
    included.append(copy(src, B / 'execution_evidence/app_native_execution_001' / name))
for req in sorted(E.glob('REQUEST_*.json')):
    if load(req)['method'] not in {'thread/goal/get', 'thread/goal/set'}:
        continue
    included.append(copy(req, B / 'execution_evidence/app_native_execution_001' / req.name))
    ret = E / req.name.replace('REQUEST_', 'RESPONSE_')
    if ret.exists():
        included.append(copy(ret, B / 'execution_evidence/app_native_execution_001' / ret.name))
for name in manifest['runtime_receipts']:
    src = B / 'runtime' / name
    assert src.is_file() and src.resolve().is_relative_to((B / 'runtime').resolve()), name
    included.append(copy(src, B / 'execution_evidence' / name))

roots = set(manifest['root_documents']) | {'ARCHIVE_CURATION.json'}
save(B / 'ARCHIVE_CURATION.json', {
    'schema': 'cb-7h-01-exact-curation-v1', 'baseline': BASE,
    'created_utc': datetime.now(timezone.utc).isoformat(), 'copies_byte_exact': included,
    'native_local_only': local, 'private_transcripts_or_configuration_archived': False,
    'old_sources_changed': False, 'old_verdicts_promoted': False,
    'hashes_are_not_semantic_reading': True
})
for name in roots:
    assert (B / name).is_file(), name
root_hashes = {name: sha((B / name).read_bytes()) for name in sorted(roots)}
save(H / 'FINAL_SCOPE_READY.json', {
    'schema': 'cb-7h-01-final-scope-ready-v1', 'baseline': BASE, 'stage': 'continuation_128/CB_7H_01',
    'root_documents': root_hashes, 'old_goal_unchanged_paused': True,
    'same_topology_goal_actually_paused': True, 'all_current_stage_owned_roles_closed': True,
    'canonical_write': False, 'formalization': 'NOT_FORMALIZED',
    'archive_separate_private_ref': True, 'PR91_untouched': True
})
save(H / 'ROOT_APPROVAL_PIN.json', {
    'schema': 'cb-7h-01-root-approval-pin-v1', 'status': 'APPROVED_FOR_EXACT_ARCHIVE',
    'reviewed_by': 'root_adjudicator', 'baseline': BASE, 'stage': 'continuation_128/CB_7H_01',
    'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'canonical_promotion': False
})

paths = [B / name for name in roots]
for folder in ('topology_T033', 'execution_evidence', 'PROMPT_LINEAGE', 'dependencies'):
    paths.extend((B / folder).rglob('*'))
# The raw GitHub HTTP body and event stream remain local. Exact TASK/MANIFEST
# and reviewed GET receipts, not the whole transport directory, are authorized.
allowed_web_task_names = {'TASK.md', 'MANIFEST.json', 'MANIFEST_VERIFIED.json',
                         'INPUT_READ_RECEIPT.json', 'READ_ADAPTER_PROVENANCE.json',
                         'read_fixed_task.py'}
assert set(manifest['web_task_documents']).issubset(allowed_web_task_names)
assert {'TASK.md','MANIFEST.json','MANIFEST_VERIFIED.json','INPUT_READ_RECEIPT.json'}.issubset(set(manifest['web_task_documents']))
for name in manifest['web_task_documents']:
    src = B / 'web_task' / name
    assert src.is_file() and src.parent == B / 'web_task'
    paths.append(src)
for name in manifest['publication_sources']:
    src = B / name
    assert src.is_file() and src.resolve().is_relative_to(B.resolve()), name
    paths.append(src)
for name in ('ROOT_FINAL_MANIFEST.json', 'FINAL_SCOPE_READY.json', 'ROOT_APPROVAL_PIN.json', 'ISSUE_COMMENT_TEMPLATE.md'):
    paths.append(H / name)
rows = []
for f in sorted({x for x in paths if x.is_file()}):
    raw = f.read_bytes()
    check(f, raw)
    rows.append({'path': f.relative_to(REPO).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)})
prefix = B.relative_to(REPO).as_posix() + '/'
assert rows and all(row['path'].startswith(prefix) for row in rows)
save(H / 'ALLOWLIST.json', {
    'schema': 'cb-7h-01-exact-additive-allowlist-v1', 'baseline': BASE, 'prefix': prefix,
    'files': rows, 'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'root_approval_pin_sha256': sha((H / 'ROOT_APPROVAL_PIN.json').read_bytes())
})
print(json.dumps({'archive_files': len(rows), 'native_copies': len(included), 'native_local_only': len(local), 'new_remote_writes': 0}))
