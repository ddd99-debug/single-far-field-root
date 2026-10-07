"""Extract only explicitly supplied accompanying file fences; preserve source packet."""
from pathlib import Path
import hashlib, json, re, subprocess, sys, time

base = Path(__file__).resolve().parent
packet = base / 'prompt.md'
text = packet.read_text(encoding='utf-8')
submitted = base / 'submitted_artifacts'
repro = base / 'reproduction'
submitted.mkdir(exist_ok=False)
repro.mkdir(exist_ok=False)
manifest = {'packet_sha256': hashlib.sha256(packet.read_bytes()).hexdigest(), 'files': {},
            'python': sys.executable, 'python_version': sys.version,
            'RH_MODE': 'AUDIT_RH', 'effective_backend': 'UNVERIFIED'}
pattern = r'^# Complete accompanying file: ([A-Za-z0-9_.]+)\s*\n\s*```[^\n]*\n(.*?)\n```'
for match in re.finditer(pattern, text, flags=re.M | re.S):
    name, body = match.groups()
    data = (body + '\n').encode('utf-8')
    (submitted / name).write_bytes(data)
    if name.endswith('.py'):
        (repro / name).write_bytes(data)
    manifest['files'][name] = hashlib.sha256(data).hexdigest()
assert {'phase_certificate.py', 'dyadic_interval.py', 'root_certificate_library.py',
        'derivative_budget.py', 'check_phase_exact.py', 'check_exported_assertions.py',
        'phase_certificate_exact.json', 'certificate_core_exact.json', 'certificate_tail_exact.json'} <= manifest['files'].keys()
(base / 'extraction_manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
print(json.dumps(manifest, indent=2), flush=True)
