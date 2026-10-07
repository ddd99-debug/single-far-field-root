"""Read-only author packet binding and independent review freeze (stdlib only)."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import difflib
import json

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent.parent
AUTHOR = PHASE / 'tasks' / 'B2'
FROZEN = HERE / 'B2_FROZEN_INPUT'
EXPECTED = {
    'STATEMENT_V2.md': '377b5a2ac520c1c51eecb2dd819862eb216585201e23a15d71cfc5148ca7eff3',
    'PROOF_V2.md': '8fe3b354c3e1c4ecd1f946379f3aee0a7c222a7d564ef81138b3c22bf75e107e',
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

log = []
old = json.loads((HERE / 'B2_INPUT_BINDING.json').read_text(encoding='utf-8-sig'))
for item in old['inputs']:
    name = Path(item['source']).name
    current = (AUTHOR / name).read_bytes()
    frozen = (FROZEN / name).read_bytes()
    assert sha(current) == item['sha256'], name + ': author bytes changed'
    assert frozen == current, name + ': original frozen bytes differ'
    log.append(name + ': original and frozen hashes match ' + item['sha256'])

source = AUTHOR / 'sources' / 'colton-kress-2009.txt'
assert sha(source.read_bytes()) == old['source']['sha256']
log.append('primary source text hash unchanged: ' + old['source']['sha256'])

items = []
for name in ('STATEMENT_V2.md', 'PROOF_V2.md', 'REPAIR_NOTE_V2.md', 'CHECKSUMS_V2.sha256'):
    data = (AUTHOR / name).read_bytes()
    digest = sha(data)
    if name in EXPECTED:
        assert digest == EXPECTED[name], name + ': announced binding mismatch'
    destination = FROZEN / name
    if destination.exists():
        assert destination.read_bytes() == data, name + ': freeze is immutable'
    else:
        destination.write_bytes(data)
    items.append({'source': 'phase_081/tasks/B2/' + name, 'bytes': len(data), 'sha256': digest})
    log.append(name + ': frozen byte binding ' + digest)

stamp = datetime.now(timezone.utc).isoformat()
binding = {'captured_utc': stamp, 'inputs': items, 'original_binding': 'B2_INPUT_BINDING.json',
           'all_original_and_primary_source_hashes_unchanged': True}
(HERE / 'B2_V2_INPUT_BINDING.json').write_text(json.dumps(binding, indent=2) + '\n', encoding='utf-8')

delta = []
for name in ('STATEMENT', 'PROOF'):
    first = (FROZEN / (name + '.md')).read_text(encoding='utf-8-sig').splitlines(keepends=True)
    second = (FROZEN / (name + '_V2.md')).read_text(encoding='utf-8-sig').splitlines(keepends=True)
    delta.extend(difflib.unified_diff(first, second, fromfile=name+'.md', tofile=name+'_V2.md'))
(HERE / 'B2_V2_DELTA.patch').write_text(''.join(delta), encoding='utf-8')
log.append('BOUND DELTA: B2_V2_DELTA.patch')
log.append('UTC: ' + stamp)
(HERE / 'B2_BINDING_CHECK.log').write_text('\n'.join(log) + '\n', encoding='utf-8')
print('\n'.join(log))
