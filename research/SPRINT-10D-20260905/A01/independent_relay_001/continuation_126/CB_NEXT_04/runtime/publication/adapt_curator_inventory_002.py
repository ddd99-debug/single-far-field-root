"""Validate T031's actual structured LOCAL_ONLY inventory, preserving helper001.

No publication/approval is performed. All original privacy, completion, Goal,
exact-byte, C064 and index guards remain in the new current-stage helper.
"""
from pathlib import Path
import hashlib, json
H = Path(__file__).resolve().parent
old = H/'curate_cb_next_04.py'
new = H/'curate_cb_next_04_002.py'
receipt = H/'CURATOR_INVENTORY_ADAPTATION_002.json'
assert not new.exists() and not receipt.exists()
raw = old.read_bytes()
src = raw.decode('utf-8')
needle = "for declared in load(N / 'LOCAL_ONLY_INVENTORY_001.json'):\n"
replacement = '''inventory = load(N / 'LOCAL_ONLY_INVENTORY_001.json')
if isinstance(inventory, dict):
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
'''
assert src.count(needle) == 1
src = src.replace(needle, replacement)
new.write_text(src, encoding='utf-8', newline='\n')
record = {'schema':'cb-next-04-curator-inventory-adaptation-v2',
    'old_helper_sha256':hashlib.sha256(raw).hexdigest(),
    'new_helper_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),
    'change':'Validate and read actual structured LOCAL_ONLY inventory files/declarations; preserve frozen native bytes and original helper.',
    'completion_pause_approval_privacy_index_C064_guards_unchanged':True,
    'remote_writes':0,'mathematical_verdict_change':False,
    'original_helper_was_not_executed_or_overwritten':True}
receipt.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(record))
