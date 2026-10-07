"""One-shot private byte seal only; does not execute mathematical source code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def create(name, data):
    with (ROOT / name).open('xb') as stream:
        stream.write(data)
    assert (ROOT / name).read_bytes() == data

binding = json.loads((ROOT / 'SOURCE_BINDING.json').read_bytes())
source = Path(binding['source']).read_bytes()
snapshot = (ROOT / binding['snapshot']).read_bytes()
assert source == snapshot
assert len(source) == binding['bytes'] and sha(source) == binding['sha256']
for name in ('READOUT.md', 'MANIFEST.json', 'CHECKSUMS.sha256'):
    assert not (ROOT / name).exists(), f'Already exists: {name}'

now = datetime.now(timezone.utc).isoformat()
readout = f'''# Final private readout

Observed sealing time: {now}

The original root proof and its snapshot were compared by complete bytes at this time and agree: 8891 bytes, SHA256 {binding['sha256']}.

The proof constructs an explicit positive real coefficient sequence with P=K=1 and epsilon_n=exp(-Tn)cos(pi n/2), 0<T<log(2). It meets the same analytic germ at every fixed 0<S<=T, but its tangential Borel logarithmic growth constant is 2exp(-T/2)sqrt(tau), strictly exceeding the unperturbed sqrt(2tau). Complete reflected terms, both signs, finite heads, absolute convergence and sector asymptotics are proved.

This is AUTHOR mathematics, not fresh verified. It disproves stability of the relative tangential main term and its exact growth constant under the stated fixed-cutoff assumptions. It does not disprove a weaker positive lower bound, M99's one-carrier theorem, or the actual physical endpoint. The original problem remains unresolved.

The only execution for final sealing is byte/UTF-8/hash verification. No mathematical source, solver, native service or model was executed. Earlier construction and source capture files are preserved. No third-party raw text was acquired. This manifest binds every other current private file except MANIFEST.json and CHECKSUMS.sha256; the checksum file additionally binds the manifest, avoiding a self-reference.
'''
create('READOUT.md', readout.encode('utf-8'))

rows = []
for path in sorted(ROOT.iterdir(), key=lambda p: p.name):
    assert path.is_file(), f'Unexpected non-file: {path}'
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    rows.append({'path': path.name, 'bytes': len(data), 'sha256': sha(data)})
manifest = {
    'format': 'c016-private-author-byte-manifest-v1',
    'status': 'AUTHOR_NOT_FRESH_VERIFIED',
    'created_utc': now,
    'source_complete_bytes_rechecked': True,
    'mathematical_execution': False,
    'scope': 'Tangential main-term counterexample only; original endpoint unresolved',
    'records': rows,
    'excluded_self_and_checksum': ['MANIFEST.json', 'CHECKSUMS.sha256'],
}
manifest_data = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
create('MANIFEST.json', manifest_data)
checks = ''.join(f"{r['sha256']}  {r['path']}\n" for r in rows)
checks += f"{sha(manifest_data)}  MANIFEST.json\n"
create('CHECKSUMS.sha256', checks.encode('utf-8'))

for record in rows:
    data = (ROOT / record['path']).read_bytes()
    assert len(data) == record['bytes'] and sha(data) == record['sha256']
assert json.loads((ROOT / 'MANIFEST.json').read_bytes()) == manifest
output = {'actual_complete_byte_readback': True, 'file_count': len(rows) + 2,
          'created_utc': now, 'records': rows,
          'manifest_sha256': sha(manifest_data),
          'checksums_sha256': sha(checks.encode('utf-8'))}
print(json.dumps(output, ensure_ascii=False, indent=2))
