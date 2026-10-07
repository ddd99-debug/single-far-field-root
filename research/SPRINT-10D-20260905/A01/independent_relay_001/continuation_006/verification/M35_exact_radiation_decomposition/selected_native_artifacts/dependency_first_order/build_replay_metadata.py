from pathlib import Path
import hashlib
import json
import sys
import flint

out = Path(__file__).resolve().parent
prompt = out.parent / 'prompt.md'
raw = prompt.read_bytes()
marker = b'# Complete accompanying file: certify_complex_dipole.py'
start = raw.index(marker)
opening = raw.index(b'```python', start)
body_start = raw.index(b'\n', opening) + 1
closing = raw.index(b'```', body_start)
body = raw[body_start:closing]
raw_source = out / 'certify_complex_dipole.as-supplied-block.py'
raw_source.write_bytes(body)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def normalized(data):
    return data.replace(b'\r\n', b'\n').rstrip(b'\r\n') + b'\n'

replay = out / 'certify_complex_dipole.py'
assert normalized(body) == normalized(replay.read_bytes())
assert json.loads((out/'complex_dipole_certificate.json').read_text()) == json.loads((out/'complex_dipole_certificate.fresh.json').read_text())
meta = {
    'role': 'first_order_dependency',
    'RH_MODE': 'AUDIT_RH',
    'allowed_history': 'Only this run prompt.md and local skill/tool infrastructure. No previous verdict or frozen source consulted.',
    'python_executable': sys.executable,
    'python_version': sys.version,
    'flint_version': flint.__version__,
    'prompt_path': str(prompt.resolve()),
    'prompt_bytes': len(raw),
    'prompt_sha256': sha(raw),
    'source_body_byte_start': body_start,
    'source_body_byte_end_exclusive': closing,
    'exact_supplied_block_file': raw_source.name,
    'exact_supplied_block_sha256': sha(body),
    'executed_source_file': replay.name,
    'executed_source_sha256': sha(replay.read_bytes()),
    'canonical_lf_source_sha256': sha(normalized(body)),
    'executed_vs_supplied': 'Identical after CRLF-to-LF conversion and normalization to one final newline; no token or mathematical changes.',
    'replay_command': [sys.executable,'-X','utf8',str(replay.resolve()),'--output',str((out/'complex_dipole_certificate.fresh.json').resolve())],
    'replay_exit_code': int((out/'replay.exit_code.txt').read_text().strip()),
    'fresh_certificate_sha256': sha((out/'complex_dipole_certificate.fresh.json').read_bytes()),
    'certificate_equals_supplied_after_json_parse': True,
    'stdout_sha256': sha((out/'replay.stdout.log').read_bytes()),
    'stderr_sha256': sha((out/'replay.stderr.log').read_bytes()),
    'finite_arithmetic_only': 'Arb/Acb directed interval arithmetic, ctx.prec=768; roots refined with exact fmpq bisections.',
    'remaining_uncertainty': 'No mathematical issue detected in assigned dependency. No Lean formalization or global/nonlinear theorem claim.',
}
(out/'replay_metadata.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
print(json.dumps(meta,indent=2))
