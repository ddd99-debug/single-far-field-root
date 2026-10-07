"""Honor the mathematical roles' explicit LOCAL_ONLY inventory, without changing publication guards."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
source = H / 'curate_cb_next_03_v002.py'
target = H / 'curate_cb_next_03_v003.py'
assert not target.exists()
raw = source.read_bytes()
text = raw.decode('utf-8')
anchor = "included, local = [], []\n"
assert text.count(anchor) == 1
insert = '''included, local = [], []
declared_local = {}
native_prefix = 'results/c018_topology/T030/'
for declared in load(N / 'LOCAL_ONLY_INVENTORY_001.json'):
    assert declared['path'].startswith(native_prefix), declared['path']
    relative = declared['path'][len(native_prefix):]
    file = (N / relative).resolve()
    assert file.is_relative_to(N.resolve()) and file.is_file()
    contents = file.read_bytes()
    assert len(contents) == declared['bytes'] and sha(contents) == declared['sha256'], relative
    declared_local[relative] = declared
'''
text = text.replace(anchor, insert)
anchor2 = "    elif 'sources' in rel.parts:\n"
assert text.count(anchor2) == 1
text = text.replace(anchor2, "    elif rel.as_posix() in declared_local:\n        why = 'Author explicitly marked LOCAL_ONLY; exact original inventory hash/length verified.'\n" + anchor2)
target.write_text(text, encoding='utf-8', newline='\n')
receipt = H / 'CURATOR_DECLARED_LOCAL_ONLY_SCOPE_CORRECTION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({
    'at_utc': datetime.now(timezone.utc).isoformat(),
    'source': source.name, 'source_sha256': hashlib.sha256(raw).hexdigest(),
    'destination': target.name, 'destination_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
    'change': 'Honor explicit native LOCAL_ONLY inventory, including B/PUBLIC_RETRIEVAL_RECORD.json outside a LOCAL_ONLY directory; check exact paths and hashes before excluding.',
    'authentication_policy_approval_tree_guards_changed': False,
    'executed_curation_or_remote_mutation': False
}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(receipt.read_text(encoding='utf-8'))
