"""Read back the native verdict, recheck frozen inputs, and seal run artifacts."""
from pathlib import Path
import datetime, hashlib, json

base = Path(__file__).resolve().parent
receipt = json.loads((base / 'restored/RESTORATION_RECEIPT.json').read_bytes())
originals = receipt['restored_files']
assert len(originals) == 113
for item in originals:
    path = (base / 'restored' / item['path']).resolve()
    assert path.is_relative_to(base / 'restored')
    raw = path.read_bytes()
    assert len(raw) == item['bytes']
    assert hashlib.sha256(raw).hexdigest() == item['sha256']

output = base / 'verification.json'
payload = json.loads(output.read_bytes())
assert set(payload) == {'verification_report', 'verdict', 'repair_hints'}
report = payload['verification_report']
assert set(report) == {'summary', 'critical_errors', 'gaps'}
assert isinstance(report['summary'], str) and report['summary']
assert report['critical_errors'] == [] and report['gaps'] == []
assert payload['verdict'] == 'correct' and payload['repair_hints'] == ''
for name in ('RESULT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd'):
    assert (base / name).is_file()
validation = {'validated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'native_output_readback': True,
              'verification_sha256': hashlib.sha256(output.read_bytes()).hexdigest(),
              'frozen_originals_unchanged': len(originals),
              'strict_verdict_rule_satisfied': True,
              'scope': 'Seven M100 scoped acceptance groups; original problem unresolved.'}
(base / 'OUTPUT_VALIDATION.json').write_text(json.dumps(validation, indent=2) + '\n', encoding='utf-8')

seal = base / 'CHECKSUMS.sha256'
# log.md is owned by the running native service and can change after this turn.
excluded = {seal, base / 'log.md'}
paths = sorted(p for p in base.rglob('*') if p.is_file() and p not in excluded)
lines = [hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.relative_to(base).as_posix() for p in paths]
seal.write_text('\n'.join(lines) + '\n', encoding='utf-8')
for line in seal.read_text(encoding='utf-8').splitlines():
    digest, relative = line.split('  ', 1)
    assert hashlib.sha256((base / relative).read_bytes()).hexdigest() == digest
print(json.dumps({**validation, 'sealed_files': len(paths), 'checksums_readback': True}, indent=2))
