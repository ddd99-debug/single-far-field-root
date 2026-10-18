"""Interpret existing author ledger schemas without rewriting their evidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
R = Path(__file__).resolve().parent
p = R/'audit_dispatches.py'
before = p.read_bytes()
snapshot = R/'DISPATCH_AUDIT_FIRST_CLOSURE_ATTEMPT.json'
assert not snapshot.exists()
snapshot.write_bytes((R/'DISPATCH_AUDIT.json').read_bytes())
s = p.read_text(encoding='utf-8')
old = "'visible_message_path', 'actual_path']"
assert s.count(old) == 1
s = s.replace(old, "'visible_message_path', 'actual_path', 'file']")
old = "    role = row.get('role', '')"
assert s.count(old) == 1
s = s.replace(old, "    role = row.get('role', row.get('lane', ''))")
old = "        and later['record'].get('supersedes_untransmitted') == item['path']]"
assert s.count(old) == 1
s = s.replace(old, "        and (later['record'].get('supersedes_untransmitted') == item['path']\n             or (Path(item['path']).stem + ' was prepared but not dispatched')\n                in str(later['record'].get('note', '')))]")
p.write_text(s, encoding='utf-8', newline='\n')
record = {'recorded_at_utc': datetime.now(timezone.utc).isoformat(),
    'purpose': 'Archival schema correction only, after deadline and actual Goal pause.',
    'evidence': ['A/B use file and lane keys for pre-saved dispatches',
                 'C dispatch_002 note explicitly states dispatch_001 was prepared but not dispatched; actual child trace has no call between the saves'],
    'preserved_first_closure_audit': snapshot.name,
    'before_sha256': hashlib.sha256(before).hexdigest(), 'after_sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
    'native_prompts_or_ledgers_modified': False,
    'transport_limitation': 'Actor/method/target/time association only; protected message transport remains not byte-attested.'}
(R/'FINAL_AUDIT_SCHEMA_CORRECTION.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n',encoding='utf-8')
print(json.dumps(record, ensure_ascii=False))
