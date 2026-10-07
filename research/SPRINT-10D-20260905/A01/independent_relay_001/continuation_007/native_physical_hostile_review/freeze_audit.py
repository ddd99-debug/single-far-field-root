"""Bind the read-only native proof and freeze the independent content audit."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json

HERE=Path(__file__).resolve().parent
RELAY=HERE.parents[1]
GEN=RELAY/'.runtime/generation'
SOURCE=GEN/'results/relay001/main/continuation_007/physical_variations_v1'
assert not (HERE/'FREEZE_MANIFEST.json').exists()
snap=HERE/'snapshots'
snap.mkdir(exist_ok=True)
source_records=[]
for name in ('statement.md','blueprint_verified.md','ASSEMBLY_AUDIT.json'):
    p=SOURCE/name
    data=p.read_bytes()
    destination=snap/name
    if destination.exists():
        assert destination.read_bytes()==data
    else:
        destination.write_bytes(data)
    source_records.append({'source':str(p),'bytes':len(data),
        'sha256':sha256(data).hexdigest(),'snapshot':destination.relative_to(HERE).as_posix()})
proof=(SOURCE/'blueprint_verified.md').read_bytes()
assert proof==(SOURCE/'blueprint.md').read_bytes()
assert len(proof)==81839
assert sha256(proof).hexdigest()=='0c35c8068abfd786af4997723af215d07e337920260f36955e71ae35e54d7945'
statement=(SOURCE/'statement.md').read_text(encoding='utf-8').strip()
normalized_proof=(SOURCE/'blueprint_verified.md').read_text(encoding='utf-8')
assert statement in normalized_proof
assembly=json.loads((SOURCE/'ASSEMBLY_AUDIT.json').read_text(encoding='utf-8'))
component_records=[]
for item in assembly['sources']:
    component=(GEN/item['path']).read_bytes()
    assert len(component)==item['bytes']
    assert sha256(component).hexdigest()==item['sha256']
    assert component in proof
    component_records.append({'source':str(GEN/item['path']),
        'bytes':len(component),'sha256':sha256(component).hexdigest(),
        'independently_confirmed_exact_byte_embedding':True})
for r in source_records:
    assert sha256(Path(r['source']).read_bytes()).hexdigest()==r['sha256']
files=[]
for path in sorted(HERE.rglob('*')):
    if path.is_file():
        b=path.read_bytes()
        files.append({'path':path.relative_to(HERE).as_posix(),'bytes':len(b),
                      'sha256':sha256(b).hexdigest()})
record={'frozen_at_utc':datetime.now(timezone.utc).isoformat(),
        'reviewer':'/root/azimuthal_audit',
        'finding':'No load-bearing gap found in final theorem; real-valued-space convention made explicit.',
        'full_statement_read':True,'complete_81839_byte_proof_read':True,
        'blueprint_and_blueprint_verified_exact_byte_equality':True,
        'full_statement_found_in_proof_after_newline_normalization':True,
        'native_status_not_used_as_premise':True,
        'new_native_requests':0,'new_numerical_replays':0,
        'source_files_unchanged_at_freeze':True,
        'original_goal':'UNRESOLVED',
        'sources':source_records,'complete_embedded_components':component_records,
        'files':files}
manifest=HERE/'FREEZE_MANIFEST.json'
manifest.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
all_files=files+[{'path':manifest.name,'sha256':sha256(manifest.read_bytes()).hexdigest()}]
checksum=HERE/'CHECKSUMS.sha256'
checksum.write_text(''.join(f"{v['sha256']}  {v['path']}\n" for v in all_files),encoding='utf-8')
for line in checksum.read_text(encoding='utf-8').splitlines():
    digest,relative=line.split('  ',1)
    assert sha256((HERE/relative).read_bytes()).hexdigest()==digest
print(json.dumps({'frozen_at_utc':record['frozen_at_utc'],
                  'reviewed_native_sources':source_records,
                  'hashes':{n:sha256((HERE/n).read_bytes()).hexdigest() for n in
                            ['AUDIT.md','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}},indent=2))
