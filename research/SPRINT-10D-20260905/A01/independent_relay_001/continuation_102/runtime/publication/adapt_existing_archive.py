"""Stage-local adaptation of the already used private additive archive flow.

This script prepares helpers only. It does not launch a mathematical request,
change a Git ref/index, write GitHub, or touch an older helper.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
PREV = H.parents[2] / 'continuation_101/runtime/publication'
OLD_BASE = '31e2f8d81b27c189c7e67a2755442c879aa2b6de'
BASE = 'd24fb6b1fbf98b1dd0aaa837fd24e159042a67d6'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

records = []
for old_name, new_name in (
    ('publish_stage.py', 'publish_stage.py'),
    ('c101_contract.py', 'c102_contract.py'),
    ('curate_stage.py', 'curate_stage.py'),
    ('finalize_root.py', 'finalize_root.py'),
):
    source = PREV / old_name
    raw = source.read_bytes()
    text = raw.decode('utf-8')
    text = text.replace(OLD_BASE, BASE).replace('continuation_101', 'continuation_102')
    text = text.replace('T006', 'T007').replace('c101', 'c102').replace('C101', 'C102')
    text = text.replace('stage101.index', 'stage102.index')
    if new_name == 'publish_stage.py':
        # The prior compact pointer is C101; the new compact pointer is C102.
        text = text.replace("old_tail='<!-- A01-C100-T -->\\nC100: #89; CB/SC UNRESOLVED.'",
                            "old_tail='<!-- A01-C101-T -->\\nC101: #89; CB/SC UNRESOLVED.'")
        text = text.replace(
            'Archive C102 centered real-source forcing research and scoped physical exclusion',
            'Archive C102 complete infinite-tail research and actual-source countertests')
        text = text.replace(
            'Exact source-specific mathematical scope, actual independent reviews and service evidence are recorded in RESULT.',
            'Exact mathematical scope and actual review/submission disposition are recorded in RESULT.')
    dest = H / new_name
    assert not dest.exists(), dest
    dest.write_text(text, encoding='utf-8', newline='\n')
    records.append({'source': str(source), 'source_sha256': sha(raw),
                    'destination': str(dest), 'adapted_sha256': sha(dest.read_bytes())})

destination = H / 'HELPER_ADAPTATION.json'
assert not destination.exists()
destination.write_text(json.dumps({
    'schema': 'c102-existing-private-archive-adaptation-v1',
    'at_utc': datetime.now(timezone.utc).isoformat(), 'baseline': BASE,
    'files': records,
    'scope': 'Existing sole-parent sibling commit, exact allowlist, private PR/Issue and immutable readback flow only.',
    'additional_stage_changes_required': 'Explicit no-mature-candidate review disposition and current root-document list; no old verdict or old service binding inherited.',
    'mathematical_or_remote_request': False,
    'older_helpers_changed': False,
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'adapted_helpers': len(records), 'new_platform': False,
                  'Git_or_remote_mutation': False}))
