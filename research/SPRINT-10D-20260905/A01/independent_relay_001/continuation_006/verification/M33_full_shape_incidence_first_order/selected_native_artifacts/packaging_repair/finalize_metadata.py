"""Refresh final audit metadata snapshot and checksums without altering proof results."""
from pathlib import Path
import hashlib
import json

out = Path(__file__).resolve().parent
events = out.parent.parent / 'memory' / out.name / 'events.jsonl'
(out / 'memory_snapshot' / 'events.jsonl').write_bytes(events.read_bytes())
files = sorted(p for p in out.rglob('*') if p.is_file() and p not in {out / 'log.md', out / 'CHECKSUMS.sha256'} and '__pycache__' not in p.parts)
lines = [hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(out).as_posix() for p in files]
(out / 'CHECKSUMS.sha256').write_text('\n'.join(lines) + '\n', encoding='utf-8')
for line in lines:
    expected, relative = line.split('  ', 1)
    assert hashlib.sha256((out / relative).read_bytes()).hexdigest() == expected
report = json.loads((out / 'verification.json').read_text(encoding='utf-8'))
assert report['verdict'] == 'correct'
assert report['verification_report']['critical_errors'] == []
assert report['verification_report']['gaps'] == []
print(json.dumps({'files_checked': len(files), 'verification_verdict': report['verdict'], 'verification_sha256': hashlib.sha256((out / 'verification.json').read_bytes()).hexdigest()}))
