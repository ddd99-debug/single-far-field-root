"""Prepare C105-only copies of the existing private archive helpers.

This does not run finalization, curation, policy, Git, API or model calls.
All current mathematical scope, review and privacy adjudication remain pending.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

here = Path(__file__).resolve().parent
stage = here.parents[1]
prior = stage.parent / 'continuation_104'
old_base = '2cf802afbfcf469bbb0663b1fb6499ac0c0128c6'
base = '724f7f4d465281220a0c88c1a54769d794265854'
rows = []
for old_name, new_name in (
    ('publish_stage.py', 'publish_stage.py'),
    ('c104_contract.py', 'c105_contract.py'),
    ('curate_stage.py', 'curate_stage.py'),
    ('finalize_root.py', 'finalize_root.py'),
):
    source = prior / 'runtime/publication' / old_name
    raw = source.read_bytes()
    content = raw.decode('utf-8').replace(old_base, base)
    content = content.replace('automatic_C105', 'automatic_C106')
    content = content.replace('continuation_104', 'continuation_105').replace('T009', 'T010')
    content = content.replace('c104', 'c105').replace('C104', 'C105')
    content = content.replace('stage104.index', 'stage105.index')
    if old_name == 'publish_stage.py':
        old_tail = "old_tail='<!-- A01-C103-T -->\\nC103: #89; CB/SC UNRESOLVED.'"
        new_tail = "old_tail='<!-- A01-C104-T -->\\nC104: #89; CB/SC UNRESOLVED.'"
        assert old_tail in content
        content = content.replace(old_tail, new_tail)
        content = content.replace(
            'Archive C105 joint spectral and actual radiation research',
            'Archive C105 desingularized actual core and zero-control branch research')
    target = here / new_name
    assert not target.exists(), target
    target.write_text(content, encoding='utf-8', newline='\n')
    rows.append({'source': str(source),
                 'source_sha256': hashlib.sha256(raw).hexdigest(),
                 'destination': str(target),
                 'destination_sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
receipt = {'schema': 'c105-existing-private-archive-adaptation-v1',
           'at_utc': datetime.now(timezone.utc).isoformat(), 'baseline': base,
           'files': rows, 'old_helpers_changed': False,
           'executed': False, 'current_scope_and_privacy_review_required': True,
           'Git_API_Goal_model_or_service_requests': 0}
target = here / 'HELPER_ADAPTATION.json'
assert not target.exists()
target.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'copied_helpers': len(rows),
                  'Git_API_Goal_model_or_service_requests': 0}))
