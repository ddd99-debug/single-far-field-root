"""Adapt the existing private single-writer archive guards for C101.

This changes stage-local helper source only. It performs no Git, network,
Goal, model, configuration or database operation. Finalization/publication
remain gated on exact completed evidence and an explicit root scope review.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

H = Path(__file__).resolve().parent
R = H.parents[2]
SOURCE = R / 'continuation_100/runtime/publication'
OLD_BASE = '560a46045a1b415a566534b27744262057a8646d'
BASE = '31e2f8d81b27c189c7e67a2755442c879aa2b6de'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

bindings = []
for old_name, new_name in (
    ('c100_contract.py', 'c101_contract.py'),
    ('publish_stage.py', 'publish_stage.py'),
):
    source = SOURCE / old_name
    raw = source.read_bytes()
    text = raw.decode('utf-8').replace(OLD_BASE, BASE)
    text = text.replace('C100', 'C101').replace('c100', 'c101')
    text = text.replace('continuation_100', 'continuation_101')
    text = text.replace('stage100.index', 'stage101.index')
    if old_name == 'publish_stage.py':
        text = text.replace("old_tail='<!-- A01-C099-T -->\\nC099: #89; CB/SC UNRESOLVED.'",
                            "old_tail='<!-- A01-C100-T -->\\nC100: #89; CB/SC UNRESOLVED.'")
        assert "old_tail='<!-- A01-C100-T -->" in text
        text = text.replace('Archive C101 analytic section global return research and exact evidence',
                            'Archive C101 centered real-source forcing research and scoped physical exclusion')
    target = H / new_name
    assert not target.exists(), target
    target.write_bytes(text.encode('utf-8'))
    compile(text, str(target), 'exec')
    bindings.append({'source': str(source), 'source_sha256': sha(raw),
                     'target': new_name, 'target_sha256': sha(target.read_bytes())})

receipt = H / 'HELPER_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({
    'schema': 'c101-existing-archive-helper-adaptation-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'baseline': BASE, 'bindings': bindings,
    'only_stage_metadata_and_commit_description_changed': True,
    'credential_api_privacy_policy_nonforce_tree_and_local_guards_preserved': True,
    'Goal_or_configuration_or_remote_actions': 0,
    'finalization_and_publication_not_performed': True,
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'prepared_existing_guard_helpers': len(bindings),
                  'publication_started': False, 'remote_mutations': 0}))
