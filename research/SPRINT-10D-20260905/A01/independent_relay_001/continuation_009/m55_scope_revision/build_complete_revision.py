"""Preserve each submitted full input as one exact byte block in a scope revision."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent
assert OUT.name == 'm55_scope_revision' and OUT.parent.name == 'continuation_009'
BASE = RELAY / 'continuation_009/verification/M55_single_flat_family_spectral_repair_and_global_Cauchy_interface'
REVIEW = OUT.parent / 'm55_scope_review'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def record(data):
    return {'bytes': len(data), 'sha256': sha(data)}

def write_new(name, data):
    path = OUT / name
    assert path.parent.resolve() == OUT and not path.exists(), f'Preserve existing {path}'
    path.write_bytes(data)

def write_json(name, data):
    write_new(name, (json.dumps(data, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))

prefix = (OUT / 'SCOPE_PREFIX.md').read_bytes()
suffix = (OUT / 'EMPTY_BRANCH_SUPPLEMENT.md').read_bytes()
expected = {
    'statement.md': 'b8ee21956fc762ba10c4b775da7340ab6d3cb219ef2aa90baf9c91575f8b0735',
    'proof.md': 'f4df34a9f90046e6572aa07421ede8fbc265e5d42687a67a15d0cf1b404d6e28',
}
records = []
for name, expected_sha in expected.items():
    original = (BASE / name).read_bytes()
    assert sha(original) == expected_sha
    assert original == (REVIEW / ('M55_' + name)).read_bytes()
    revised = prefix + original + suffix
    start, end = len(prefix), len(prefix) + len(original)
    assert revised[start:end] == original
    assert revised.count(original) == 1
    target = name.split('.')[0].upper() + '.md'
    write_new(target, revised)
    records.append({
        'source': str((BASE / name).relative_to(RELAY)).replace('\\', '/'),
        'source_record': record(original), 'output': target,
        'output_record': record(revised),
        'original_exact_byte_block_start_zero_based': start,
        'original_exact_byte_block_end_exclusive': end,
        'original_exact_byte_block_occurrences': 1,
        'prefix_record': record(prefix), 'suffix_record': record(suffix),
        'original_unchanged_after_write': (BASE / name).read_bytes() == original,
        'no_internal_byte_edits': True,
    })

when = datetime.now(timezone.utc).isoformat()
write_json('EXACT_ADDED_BYTES.json', {
    'created_at_utc': when,
    'operation': 'prefix bytes + complete original byte block + suffix bytes',
    'prefix_source': 'SCOPE_PREFIX.md', 'suffix_source': 'EMPTY_BRANCH_SUPPLEMENT.md',
    'records': records,
    'reason': 'Independent M55 scope audit found that C/D need explicit nonempty outer obstacle and nonempty connected open shell; no other mathematical construction change.',
    'verifier_status': 'No verdict read or represented here; no native operation performed.',
    'original_goal': 'Unchanged; empty branch proved separately, remaining original Goal unresolved',
})
review_sources = {}
for name in ['AUDIT.md', 'CONSOLIDATED_SCOPE_CORRECTION.md', 'FREEZE_MANIFEST.json']:
    review_sources['continuation_009/m55_scope_review/' + name] = record((REVIEW / name).read_bytes())
write_json('SOURCE_BINDING.json', {
    'created_at_utc': when, 'original_complete_inputs': records,
    'review_sources': review_sources,
    'all_complete_original_inputs_preserved': True,
    'new_native_request': False, 'old_source_writes': False,
    'original_goal_completed': False,
})

changelog = '''# Exact scope-only revision of the complete M55 packet

Both revised files contain, in order, the exact bytes of SCOPE_PREFIX.md,
the corresponding entire submitted M55 input as one unchanged continuous
byte block, and the exact bytes of EMPTY_BRANCH_SUPPLEMENT.md. There are
no deletions, substitutions, or internal line-ending changes in the
original complete input. EXACT_ADDED_BYTES.json records each zero-based
byte interval and the full source/output/prefix/suffix hashes.

The prefix explicitly restricts C/D and their supporting general lemmas
to nonempty D_b and a nonempty connected open shell. It takes priority
over the older abbreviated hypotheses in the preserved appendices.
All A/B quantifiers and constructions are unchanged. The suffix proves
the empty-obstacle branch for the original coefficient-one plane. The
original admissible class is not narrowed, and the remaining original
Goal is not declared solved.

This is a complete new statement and complete new proof prepared for a
later fresh check by the parent, not a one-sentence verification request.
The worker has neither read a verdict from nor interacted with the
original M55 native run, and has submitted no new request. The reason
for this revision is the separately frozen independent scope audit.
Historical source-status sentences within the original byte blocks are
preserved as source history, not updated process reports.
'''
write_new('CHANGELOG.md', changelog.encode('utf-8'))
files = {p.name: record(p.read_bytes()) for p in sorted(OUT.iterdir()) if p.is_file()}
write_json('FREEZE_MANIFEST.json', {
    'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
    'mathematical_scope': 'Complete M55 A-D packet with priority nonempty C/D geometry and full original fixed-plane empty-obstacle branch',
    'status': 'PREPARED_COMPLETE_REVISION_NOT_SUBMITTED_BY_WORKER',
    'files': files, 'all_original_input_blocks_exact': True,
    'new_native_or_numerical_run': False,
    'git_goal_B_publication_actions': False,
})
checksums = '\n'.join(sha(p.read_bytes()) + '  ' + p.name for p in sorted(OUT.iterdir()) if p.is_file()) + '\n'
write_new('CHECKSUMS.sha256', checksums.encode('ascii'))
print(json.dumps({'status': 'FROZEN_COMPLETE_REVISION',
                  'statement': record((OUT / 'STATEMENT.md').read_bytes()),
                  'proof': record((OUT / 'PROOF.md').read_bytes()),
                  'manifest': record((OUT / 'FREEZE_MANIFEST.json').read_bytes()),
                  'original_blocks_exact': True}, indent=2))
