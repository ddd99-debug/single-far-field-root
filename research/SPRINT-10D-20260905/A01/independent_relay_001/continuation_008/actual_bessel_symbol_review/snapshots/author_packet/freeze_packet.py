from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
out = Path(__file__).resolve().parent
assert out.name == 'actual_bessel_symbol_attack'
c008 = out.parent
relay = c008.parent
assert c008.name == 'continuation_008'
assert not (out / 'FREEZE_MANIFEST.json').exists(), 'Write-once freeze'
assert not (out / 'CHECKSUMS.sha256').exists(), 'Write-once freeze'
sha = lambda data: hashlib.sha256(data).hexdigest()
assert sha((out/'ACTUAL_BESSEL_SYMBOLS.md').read_bytes()) == 'b8332ad3fdf35baeeb9a96adcce196c39b2fb42464bbf32a73ec22befad148af'
assert sha((out/'ACTUAL_BESSEL_SYMBOLS_v2.md').read_bytes()) == '6382f6e47b71ec482e7c7d84f5e9a03345117dcb63ea87b4b8d9776c513887dc'
assert sha((out/'ACTUAL_BESSEL_SYMBOLS_v3.md').read_bytes()) == '9a448911dc743c859db28158b2dd1c2f57b93148ec1c3ec35baa762aa7e40968'

deps_dir = out/'dependency_snapshots'
deps_dir.mkdir(exist_ok=True)
specs = [
    ('actual_endpoint_attack/final_contrast/FIRST_BORN_ACTUAL_REDUCTION.md', 'FIRST_BORN_ACTUAL_REDUCTION.md', 'e4a4996bea7b595e845a96c51c01cba68f75a4adfc72a257c09ec5eb595d076c'),
    ('actual_endpoint_attack/LOCALIZED_ACTUAL_OUTPUT_REPRESENTATION.md', 'LOCALIZED_ACTUAL_OUTPUT_REPRESENTATION.md', '4bf4780478a50e4849d2d49226e967e97bb612b8d06fd00b1af239dd28c4627f'),
]
sources=[]
for rel, name, expected in specs:
    p=c008/rel
    data=p.read_bytes()
    assert sha(data)==expected, rel
    dst=deps_dir/name
    assert not dst.exists()
    dst.write_bytes(data)
    sources.append(dict(path=str(p),snapshot=dst.relative_to(out).as_posix(),bytes=len(data),sha256=expected,read_scope='Complete proof read in this task'))

dep_manifest=c008/'actual_endpoint_attack/final_contrast/FREEZE_MANIFEST.json'
data=dep_manifest.read_bytes()
(deps_dir/'FIRST_BORN_FREEZE_MANIFEST.json').write_bytes(data)
metadata=json.loads(data.decode('utf-8'))
transitive=[]
for item in metadata['local_mathematical_dependencies']:
    p=relay/item['path']
    current=p.read_bytes()
    assert len(current)==item['bytes'] and sha(current)==item['sha256'], item['path']
    transitive.append(dict(path=str(p),bytes=len(current),sha256=sha(current),scope='Original full dependency; hash rechecked, not replaced by verdict'))

now=datetime.now(timezone.utc).isoformat()
records=[]
for p in sorted(out.rglob('*')):
    if p.is_file():
        d=p.read_bytes()
        records.append(dict(path=p.relative_to(out).as_posix(),bytes=len(d),sha256=sha(d)))
manifest=dict(
    schema='bounded_actual_bessel_symbol_packet_v1', frozen_at=now,
    author='/root/azimuthal_audit', main='ACTUAL_BESSEL_SYMBOLS_v3.md',
    statement='STATEMENT.md', endpoint_companion='FIRST_ENDPOINT_COEFFICIENTS.md',
    native_request_by_worker=False, original_goal='UNRESOLVED',
    complete_read_sources=sources, actual_field_transitive_dependencies=transitive,
    mathematical_scope=[
        'Exact local finite real Mellin representation of actual I and both first-radiation boundary sequences, with O(delta^l) full error',
        'Atom of mass one and explicit first endpoint densities',
        'Unconditional whole reflected-sector upper bound including the complete actual E7 field remainder',
        'Separately conditional ratio interface retaining the same-cutoff ideal kernel hypotheses',
    ],
    not_claimed=['Ideal uniform Watson hypotheses','Nonzero actual completed contrast','Actual N nonrange','Nonlinear continuation','Original unrestricted fixed-plane uniqueness'],
    files=records,
)
(out/'FREEZE_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
paths=sorted(p for p in out.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
checksums=''.join(sha(p.read_bytes())+'  '+p.relative_to(out).as_posix()+'\n' for p in paths)
(out/'CHECKSUMS.sha256').write_text(checksums,encoding='utf-8',newline='\n')
for line in checksums.splitlines():
    h,name=line.split('  ',1)
    assert sha((out/name).read_bytes())==h
print(json.dumps(dict(frozen_at=now,files=len(paths)+1,hashes={name:sha((out/name).read_bytes()) for name in ['ACTUAL_BESSEL_SYMBOLS_v3.md','STATEMENT.md','FIRST_ENDPOINT_COEFFICIENTS.md','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}),ensure_ascii=False,indent=2))
