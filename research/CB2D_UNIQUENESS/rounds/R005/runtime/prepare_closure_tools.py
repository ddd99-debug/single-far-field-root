"""Adapt the existing single-writer closure script without closing this round."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
old = R.parents[1] / 'R004/runtime/close_round.py'
data = old.read_bytes()
text = data.decode('utf-8').replace('\r\n', '\n').replace('R004', 'R005').replace('r004', 'r005')
text = text.replace('root/cb2d-r005-20261016', 'root/cb2d-r005-20261017')
text = text.replace("assert stop['native_exit_code'] == 0 and not stop['error']", "assert 'native_exit_code' in stop, 'Require an actual stopped-process return.'")
text = text.replace('R001_R002_R003', 'R001_R002_R003_R004')
text = text.replace("'corner_tail': 'UNRESOLVED'", "'corner_tail': 'PROVED_SCOPED_C_INFORMAL_WITH_TWO_FRESH_FULL_CHAIN_RECONSTRUCTIONS'")
text = text.replace("'R005_started': False", "'R006_started': False")
text = text.replace("'native_stopped_at_utc': stop['at_utc'],", "'native_stopped_at_utc': stop['at_utc'],\n    'actual_native_exit_code': stop['native_exit_code'],\n    'actual_native_error': stop.get('error'),")
text = text.replace("'R001_R002_R003_R004_files_byte_unchanged': len(baseline['files']),", "'R001_R002_R003_R004_files_byte_unchanged': len(baseline['files']),\n    'C_candidate_sha256': 'b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb',\n    'first_unproved_obligation': 'M: the same complete original fixed source excludes positive actual angular mixed mass.',")
text = text.replace("assert unchanged\nchanges", "assert unchanged\nassert read(R/'ISOLATION_AUDIT.json')['old_rounds_all_unchanged']\nchanges")
dest = R / 'close_round.py'
assert not dest.exists()
dest.write_text(text, encoding='utf-8')
(R / 'CLOSURE_TOOL_PREPARATION.json').write_text(json.dumps({
    'prepared_at_utc': datetime.now(timezone.utc).isoformat(),
    'source': str(old), 'source_sha256': hashlib.sha256(data).hexdigest(),
    'prepared_path': 'close_round.py', 'prepared_sha256': hashlib.sha256(dest.read_bytes()).hexdigest(),
    'status': 'PREPARED_NOT_EXECUTED',
    'scope': 'Closure still requires actual research readback, owned stop, original Goal pause and final evidence-based report. No closure, pause, commit or push was performed by this preparation.'
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'prepared': str(dest), 'closure_executed': False}))
