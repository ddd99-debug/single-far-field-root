"""Assemble exact local source texts and the unchanged original target, once."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path.cwd().resolve()
PID = 'relay001/continuation_016_mellin_borel'
REF = ROOT / 'data' / (PID + '.refs')
OUT = ROOT / 'results' / PID
LOG = ROOT / 'logs' / PID

def local(path):
    path = path.resolve()
    assert path.is_relative_to(ROOT), str(path)
    return path

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_once(path, data):
    path = local(path)
    assert path.is_relative_to(OUT) or path.is_relative_to(LOG)
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

def json_bytes(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False) + '\n').encode('utf-8')

# Do not follow any historical source-origin paths in the staged metadata.
frozen = []
for line in (REF / 'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    expected, name = line.split(None, 1)
    source = local(REF / name.strip().replace('\\', '/'))
    assert source.is_relative_to(REF)
    raw = source.read_bytes()
    assert sha(raw) == expected.lower(), str(source)
    frozen.append({'path': source.relative_to(ROOT).as_posix(),
                   'bytes': len(raw), 'sha256': sha(raw)})

intro = '''# Complete staged dependency texts

RH_MODE=RETHLAS_ONLY. This is an exact-text private review packet for the
matching lane. These are source documents, not imported verdicts. Historical
labels and unrelated higher-jet statements remain visible in their complete
documents but are not premises or audit conclusions. AUDIT.md specifies the
exact dependency boundary. PROOF_NEW.md and blueprint.md contain the new
author derivations and their explicit unresolved full-source implication.

Each SOURCE block below contains the complete original source bytes. The
start/end offsets in DEPENDENCY_BINDINGS.json are UTF-8 byte offsets into
this file, with the end exclusive. They permit exact extraction, including
original line endings and any byte-order mark. Additional source code,
certificates and raw evidence remain complete in their staged paths and
are individually hash-bound in that same JSON. No origin path was opened.

'''.encode('utf-8')
parts = [intro]
offset = len(intro)
texts = []
for source in sorted(REF.rglob('*.md'), key=lambda p: p.relative_to(REF).as_posix()):
    source = local(source)
    assert source.is_relative_to(REF)
    if 'retrieval' in source.relative_to(REF).parts:
        continue
    raw = source.read_bytes()
    name = source.relative_to(REF).as_posix()
    header = ('\n\n<!-- SOURCE BEGIN: ' + name + ' -->\n'
              + '<!-- SHA256: ' + sha(raw) + ' -->\n\n').encode('utf-8')
    trailer = ('\n\n<!-- SOURCE END: ' + name + ' -->\n').encode('utf-8')
    start = offset + len(header)
    texts.append({'source': source.relative_to(ROOT).as_posix(),
                  'bytes': len(raw), 'sha256': sha(raw),
                  'start_byte_in_complete_dependencies': start,
                  'end_byte_exclusive': start + len(raw)})
    parts.extend([header, raw, trailer])
    offset += len(header) + len(raw) + len(trailer)
complete = b''.join(parts)
assert len(complete) == offset
for item in texts:
    raw = complete[item['start_byte_in_complete_dependencies']:item['end_byte_exclusive']]
    assert raw == local(ROOT / item['source']).read_bytes()
write_once(OUT / 'COMPLETE_DEPENDENCIES.md', complete)

task_path = local(ROOT / 'data' / (PID + '.md'))
task = task_path.read_bytes()
delimiter = b'## New matching native task: independent continuation research'
assert task.count(delimiter) == 1
original = task.split(delimiter, 1)[0]
assert original.startswith(b'# A fixed-incidence inverse obstacle problem')
new_proof = (OUT / 'PROOF_NEW.md').read_bytes()
target_header = b'\n\n# theorem original:fixed-incidence-obstacle-alternatives\n\n## statement\n'
target_footer = b'''## proof

The statement immediately above is the complete unchanged original problem
and independent protocol from the authoritative input, byte for byte up to
the new matching-task delimiter. Its general verifier clause is preserved
as source text; the subsequent task-specific instruction and current user
instruction prohibit a verifier in this run and expressly permit this
substantive checkpoint for the root's independent verification.

No proof of alternative A and no construction satisfying alternative B has
been obtained. The preceding scoped results concern the designated forced
auxiliary radial source. They neither change the prescribed k,d or incident
amplitude nor establish an admissible physical obstacle pair. The one first
open arrow for this lane is the complete residual noncancellation stated
above: B(Psi0)=BM+BR must be shown not to extend single-valuedly and
holomorphically throughout zeta!=0. All terms of the source-defined R are
retained. No unproved application is made a hypothesis of the original target.

Terminal verdict: CHECKPOINT.
'''
blueprint = new_proof + target_header + original + target_footer
original_start = len(new_proof) + len(target_header)
original_end = original_start + len(original)
assert blueprint[original_start:original_end] == original
assert not (OUT / 'blueprint_verified.md').exists()
write_once(OUT / 'blueprint.md', blueprint)

binding = {'problem_id': PID,
           'assembled_utc': datetime.now(timezone.utc).isoformat(),
           'scope': 'Source-byte identity is provenance, not mathematical acceptance.',
           'complete_dependencies_sha256': sha(complete),
           'complete_text_documents': texts,
           'all_original_checksum_bound_sources': frozen,
           'original_target': {'task_path': task_path.relative_to(ROOT).as_posix(),
                               'complete_task_sha256': sha(task),
                               'prefix_delimiter': delimiter.decode(),
                               'bytes': len(original), 'sha256': sha(original),
                               'start_byte_in_blueprint': original_start,
                               'end_byte_exclusive': original_end},
           'new_proof_sha256': sha(new_proof),
           'blueprint_sha256': sha(blueprint)}
write_once(OUT / 'DEPENDENCY_BINDINGS.json', json_bytes(binding))

gate = json.loads((OUT / 'GATE_RECORD.json').read_text(encoding='utf-8-sig'))
assert sha((OUT / 'INITIAL_ASSESSMENT.md').read_bytes()) == gate['assessment_sha256'].lower()
report = {'timestamp_utc': datetime.now(timezone.utc).isoformat(),
          'all_frozen_source_hashes_match': len(frozen),
          'complete_source_texts_byte_checked': len(texts),
          'original_target_prefix_bytes': len(original),
          'original_target_exact_equality': True,
          'assessment_hash_still_matches_gate': True,
          'verified_blueprint_absent': True,
          'blueprint_bytes': len(blueprint),
          'complete_dependencies_bytes': len(complete),
          'scope': 'Artifact integrity only; no proof verifier was called.'}
write_once(LOG / 'assembly_qa.json', json_bytes(report))
print(json.dumps(report, indent=2))
