"""One-time local freeze; writes exclusively beside this script."""
import difflib
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

out = Path(__file__).resolve().parent
if (out / 'FREEZE_MANIFEST.json').exists():
    raise SystemExit('Already frozen; do not overwrite this packet.')
relay = out.parents[1]
proof = out / 'PROOF.md'
old = proof.read_bytes()
before = 'choose M>=sup V with M>=0. It satisfies (Delta-M)v=(V-lambda-M)v<=0.'
after = 'choose M>=max{0,sup(V-lambda)}. It satisfies (Delta-M)v=(V-lambda-M)v<=0.'
assert old.decode('utf-8').count(before) == 1
(out / 'PROOF_DRAFT_001.md').write_bytes(old)
new = old.decode('utf-8').replace(before, after).encode('utf-8')
proof.write_bytes(new)
diff = ''.join(difflib.unified_diff(old.decode('utf-8').splitlines(True),
                                  new.decode('utf-8').splitlines(True),
                                  fromfile='PROOF_DRAFT_001.md', tofile='PROOF.md'))
(out / 'HOPF_SIGN_REPAIR.diff').write_text(diff, encoding='utf-8')
utc = datetime.now(timezone.utc).isoformat()
inputs = []
for relative in [
    'continuation_006/research/native/circulation_v1/statement.md',
    'continuation_006/research/native/circulation_v1/blueprint.md',
    'continuation_006/research/native/current_helper/DIAGNOSTICS.md',
]:
    source = relay / relative
    data = source.read_bytes()
    snapshot = out / 'source_snapshots' / relative
    snapshot.parent.mkdir(parents=True, exist_ok=True)
    snapshot.write_bytes(data)
    inputs.append({'source_relative_to_relay': relative,
                   'snapshot_relative_to_packet': snapshot.relative_to(out).as_posix(),
                   'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
                   'read_scope': 'Complete file, no previous verdict used as premise.'})
skill = Path('C:/Users/dell/.codex/skills/rh-workflow/SKILL.md')
skill_bytes = skill.read_bytes()
(out / 'INPUT_MANIFEST.json').write_text(json.dumps({
    'utc': utc, 'inputs': inputs,
    'skill': {'path': str(skill), 'bytes': len(skill_bytes),
              'sha256': hashlib.sha256(skill_bytes).hexdigest(), 'read_complete': True}
}, ensure_ascii=False, indent=2), encoding='utf-8')
(out / 'STATE_DELTA.json').write_text(json.dumps({
    'utc': utc,
    'contract': 'A_INDEPENDENT_RELAY_V1_20260908',
    'device': 'A', 'model_effort': 'Inherited GPT-6 Astra / ultra',
    'new_candidate': 'Exact C3-deformed auxiliary complex Dirichlet cell',
    'mathematical_status': 'COMPLETE_AUXILIARY_CANDIDATE',
    'native_status': 'NOT_SUBMITTED_BY_THIS_SUBAGENT',
    'horizon_status': 'NOT_RUN',
    'numerical_verification': 'NOT_RUN; proof is analytic and uses no truncated spectrum',
    'physical_continuation': 'UNPROVED; no coefficient-one plane-plus-outgoing field or exact pair',
    'original_goal': 'UNRESOLVED', 'B_actions': [], 'publication_actions': [],
    'repair': {'description': 'Make the introductory real Hopf comparison valid also for negative eigenvalues of general bounded potentials.',
               'old_proof_sha256': hashlib.sha256(old).hexdigest(),
               'current_proof_sha256': hashlib.sha256(new).hexdigest(),
               'changed_occurrences': 1, 'diff': 'HOPF_SIGN_REPAIR.diff'},
    'preserved_history': ['Original torus diagnostic credited, not claimed new',
                          'Local complex Hopf countertest',
                          'Real failed Rethlas-Python pypdf import and successful bundled-runtime source access']
}, ensure_ascii=False, indent=2), encoding='utf-8')
files = []
for path in sorted(out.rglob('*')):
    if path.is_file():
        data = path.read_bytes()
        files.append({'path': path.relative_to(out).as_posix(), 'bytes': len(data),
                      'sha256': hashlib.sha256(data).hexdigest()})
manifest = {'utc': utc, 'scope': 'Auxiliary exact candidate; not a native verdict or original solution',
            'self_exclusion': 'FREEZE_MANIFEST.json', 'files': files}
(out / 'FREEZE_MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
for name in ['STATEMENT.md', 'PROOF.md', 'SOURCE_AUDIT.md', 'FREEZE_MANIFEST.json']:
    data = (out / name).read_bytes()
    print(name, len(data), hashlib.sha256(data).hexdigest())
print('Bound files excluding manifest:', len(files))
