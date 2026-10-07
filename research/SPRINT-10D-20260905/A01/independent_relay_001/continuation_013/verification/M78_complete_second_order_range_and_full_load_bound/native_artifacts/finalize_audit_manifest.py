"""Freeze a noncyclic verifier-private evidence manifest after final output."""
from pathlib import Path
import hashlib, json

root = Path(__file__).resolve().parent
workspace = root.parent.parent
run_id = root.name
memory = workspace / 'memory' / run_id
output = root / 'verification.json'
payload = json.loads(output.read_text(encoding='utf-8'))
assert set(payload) == {'verification_report', 'verdict', 'repair_hints'}
assert payload['verdict'] == 'correct'
assert payload['verification_report']['critical_errors'] == []
assert payload['verification_report']['gaps'] == []
assert payload['repair_hints'] == ''

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

pdf = root / 'primary_sources' / 'KIR93.pdf'
assert pdf.stat().st_size == 596291
assert sha(pdf) == '626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34'
metadata = {
    'run_id': run_id,
    'input_sha256': sha(root / 'prompt.md'),
    'verification_sha256': sha(output),
    'kirsch_pdf_sha256': sha(pdf),
    'primary_pdf_reading': 'printed pp.82-87; pp.83-87 also rendered and inspected',
    'primary_access_limitation': 'Local urllib DLMF request received HTTP 403 after Kirsch retrieval succeeded. Built-in web retrieval of DLMF 10.49 and 10.51 succeeded.',
    'excluded_runtime_owned_names': ['log.md', 'native.log', 'run_status.json'],
    'manifest_has_no_self_hash': True,
    'canonical_state_modified': False,
}
(root / 'AUDIT_METADATA.json').write_text(json.dumps(metadata, indent=2)+'\n', encoding='utf-8')
excluded = {'log.md', 'native.log', 'run_status.json'}
manifest = root / 'CHECKSUMS.sha256'
paths = [p for p in root.rglob('*') if p.is_file() and p != manifest and p.name not in excluded]
paths += [p for p in memory.rglob('*') if p.is_file()]
paths.sort(key=lambda p: p.relative_to(workspace).as_posix())
lines = [sha(p)+'  '+p.relative_to(workspace).as_posix() for p in paths]
manifest.write_text('\n'.join(lines)+'\n', encoding='utf-8')
for line in manifest.read_text(encoding='utf-8').splitlines():
    digest, relative = line.split('  ', 1)
    assert sha(workspace / relative) == digest
print(json.dumps({'verification_readback': 'PASS', 'manifest_readback': 'PASS', 'files_hashed': len(paths), 'verification_sha256': sha(output)}))
