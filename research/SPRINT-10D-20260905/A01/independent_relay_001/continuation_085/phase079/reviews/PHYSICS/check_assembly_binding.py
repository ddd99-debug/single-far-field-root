"""Exact-byte nonauthor assembly check; no mathematical verdict inferred."""
from pathlib import Path
import hashlib
import json
import sys
import difflib

base = Path('results/c018_original/C018_NATIVE_LEAD_001/phase_079')
out = base / 'reviews/PHYSICS'
version = sys.argv[1] if len(sys.argv) > 1 else 'v1'
assert version in ('v1', 'v2')
manifest_path = base / ('DRAFT_INPUT_BINDING_' + version + '.json')
manifest = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
proof = (base / manifest['proof']['file']).read_bytes()
items = []
for kind in ('statement', 'proof', 'core'):
    item = manifest[kind]
    raw = (base / item['file']).read_bytes()
    items.append(dict(kind=kind, file=item['file'], bytes=len(raw),
        sha256=hashlib.sha256(raw).hexdigest(),
        hash_matches=hashlib.sha256(raw).hexdigest() == item['sha256'],
        size_matches=('bytes' not in item or len(raw) == item['bytes']),
        assembly_occurrences=proof.count(raw) if kind == 'core' else None))

last_position = -1
for item in manifest['modules']:
    raw = (base / item['file']).read_bytes()
    position = proof.find(raw)
    record = dict(file=item['file'], bytes=len(raw),
        sha256=hashlib.sha256(raw).hexdigest(),
        hash_matches=hashlib.sha256(raw).hexdigest() == item['sha256'],
        size_matches=len(raw) == item['bytes'],
        assembly_occurrences=proof.count(raw), assembly_position=position,
        ordered_after_previous=position > last_position)
    last_position = position
    items.append(record)

carrying = Path('staged_continuation/terminal_stage_20260926e/carrying_inputs')
sources = {
    'dependencies/C084_PART_II_STATEMENT_EXACT.md': carrying / 'C084_STATEMENT.md',
    'dependencies/C084_PART_II_PROOF_EXACT.md': carrying / 'C084_PROOF.md',
    'dependencies/FIXED_OBSTACLE_AND_B4_FOUNDATIONS_EXACT.md': carrying / 'C084_PROOF.md',
}
extractions = []
for name, source in sources.items():
    raw = (base / name).read_bytes()
    source_bytes = source.read_bytes()
    extractions.append(dict(file=name, source=str(source),
        source_sha256=hashlib.sha256(source_bytes).hexdigest(),
        exact_contiguous_occurrences=source_bytes.count(raw),
        first_position=source_bytes.find(raw)))

report = dict(manifest_sha256=hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
    files=items, original_extractions=extractions,
    all_hashes_and_sizes_match=all(x['hash_matches'] and x['size_matches'] for x in items),
    all_modules_once_and_ordered=all(x['assembly_occurrences'] == 1 and x.get('ordered_after_previous', True)
        for x in items if 'assembly_position' in x),
    all_original_extractions_exact=all(x['exact_contiguous_occurrences'] == 1 for x in extractions),
    note='Exact-byte provenance only; independent proof reviews carry mathematical assessment.')
if version == 'v2':
    deltas = {}
    for prefix in ('S_DRAFT', 'P_CORE_DRAFT', 'P_DRAFT'):
        old = (base / (prefix + '_v1.md')).read_text(encoding='utf-8-sig')
        new = (base / (prefix + '_v2.md')).read_text(encoding='utf-8-sig')
        deltas[prefix] = list(difflib.unified_diff(old.splitlines(), new.splitlines(), n=1))
    report['v2_exact_text_deltas'] = deltas
text = json.dumps(report, indent=2, ensure_ascii=False) + '\n'
(out / ('ASSEMBLY_BINDING_RAW_' + version + '.json')).write_text(text, encoding='utf-8')
print(text)
