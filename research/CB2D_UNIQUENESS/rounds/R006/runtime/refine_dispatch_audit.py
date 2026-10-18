"""Correct R006 audit associations; never change original dispatch evidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R = Path(__file__).resolve().parent
script = R / 'audit_dispatches.py'
before = script.read_bytes()
audit = R / 'DISPATCH_AUDIT.json'
snapshot = R / 'DISPATCH_AUDIT_FIRST_ACTIVE_ATTEMPT.json'
if not snapshot.exists():
    snapshot.write_bytes(audit.read_bytes())
s = script.read_text(encoding='utf-8')
needle = "    # The first batch prepared uppercase A/B/C names."
block = '''    # An explicit replacement can identify a preparation that was never sent.
    # Require that no matching native call predates the replacement's save.
    superseding = [later for later in ledgers if later['ledger'] == item['ledger']
        and later['line'] > item['line']
        and later['record'].get('supersedes_untransmitted') == item['path']]
    if superseding:
        replacement = superseding[0]
        rr = replacement['record']
        replacement_time = next((rr[k] for k in ['pre_dispatch_utc', 'pre_dispatch_at_utc',
            'saved_before_dispatch_at_utc', 'actual_utc', 'utc'] if rr.get(k)), None)
        original_time = next((row[k] for k in ['pre_dispatch_utc', 'pre_dispatch_at_utc',
            'saved_before_dispatch_at_utc', 'actual_utc', 'utc'] if row.get(k)), None)
        earlier_calls = [c for c in call_candidates if isinstance(c['arguments'], dict)
            and c['actor'] == actor
            and c['name'].split('.')[-1] == mechanism.split('.')[-1]
            and target(c['arguments'].get('target', c['arguments'].get('task_name'))) == receiver
            and original_time and replacement_time
            and dt(original_time) <= dt(c['timestamp']) < dt(replacement_time)]
        if original_time and replacement_time and not earlier_calls:
            associations.append({'ledger': item['ledger'], 'line': item['line'],
                'path': item['path'], 'kind': 'superseded_preparation_not_dispatched',
                'replacement_record': {'ledger': replacement['ledger'], 'line': replacement['line']},
                'saved_file_hash_matches': item['saved_file_hash_matches'],
                'evidence': 'Explicit supersedes_untransmitted record; no same actor/method/target call between the two save times.'})
            continue
'''
assert s.count(needle) == 1
s = s.replace(needle, block + needle)
old = "        if (call['call_id'] not in used and actor == call['actor'] and"
new = old + "\n            call['name'].split('.')[-1] == mechanism.split('.')[-1] and"
assert s.count(old) == 1
s = s.replace(old, new)
script.write_text(s, encoding='utf-8', newline='\n')
record = {
    'observed_at_utc': datetime.now(timezone.utc).isoformat(),
    'reason': 'The inherited audit greedily assigned an explicitly superseded B preparation to its later spawn, then assigned the replacement spawn preparation to a send_message call. This is an audit-association bug, not an additional dispatch.',
    'fix': 'Honor explicit untransmitted supersession only after checking the actual interval, and require the actual method to match the declared method.',
    'preserved_first_audit': snapshot.name,
    'audit_script_before_sha256': hashlib.sha256(before).hexdigest(),
    'audit_script_after_sha256': hashlib.sha256(script.read_bytes()).hexdigest(),
    'original_dispatch_artifacts_modified': False,
    'first_repair_attempt': 'Public tool chunk b76fd8 returned AssertionError at multiline search because the inherited script contains extra blank lines. It saved the first audit snapshot but did not write the audit script. The replacement now matches one unique line.',
    'transport_limitation': 'Protected transport still cannot be independently byte-compared. Native main separately preserved its visible B text difference and correction.'
}
(R / 'AUDIT_ASSOCIATION_CORRECTION.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(record, ensure_ascii=False))
