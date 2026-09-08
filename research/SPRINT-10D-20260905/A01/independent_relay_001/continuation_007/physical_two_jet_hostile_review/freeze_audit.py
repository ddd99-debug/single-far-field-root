"""Freeze this completed independent audit; never writes outside this directory."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json

root = Path(__file__).resolve().parent
manifest_path = root / 'FREEZE_MANIFEST.json'
checksum_path = root / 'CHECKSUMS.sha256'
assert not manifest_path.exists() and not checksum_path.exists()
record = json.loads((root/'RECORD_AND_REPLAY.json').read_text(encoding='utf-8'))
for entry in record['sources']:
    data = Path(entry['source']).read_bytes()
    assert sha256(data).hexdigest() == entry['sha256']
    assert (root/entry['snapshot']).read_bytes() == data
items = []
for path in sorted(root.rglob('*')):
    if path.is_file():
        data=path.read_bytes()
        items.append({'path':path.relative_to(root).as_posix(),
                      'bytes':len(data),'sha256':sha256(data).hexdigest()})
manifest={'frozen_at_utc':datetime.now(timezone.utc).isoformat(),
          'reviewer':'/root/azimuthal_audit',
          'reviewed_proof_sha256':'f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69',
          'finding':'No material mathematical defect found within the stated two-jet equivalence.',
          'not_a_native_verifier_verdict':True,
          'actual_C_rapid_decrease':'NOT_ESTABLISHED',
          'original_goal':'UNRESOLVED',
          'source_files_unchanged_at_freeze':True,
          'local_certificate_replay_exit_code':record['exit_code'],
          'local_replay_full_parsed_json_equality':record['parsed_json_exact_equality'],
          'files':items}
manifest_path.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
all_items=items+[{'path':manifest_path.name,'sha256':sha256(manifest_path.read_bytes()).hexdigest()}]
checksum_path.write_text(''.join(f"{r['sha256']}  {r['path']}\n" for r in all_items),encoding='utf-8')
for line in checksum_path.read_text(encoding='utf-8').splitlines():
    digest,relative=line.split('  ',1)
    assert sha256((root/relative).read_bytes()).hexdigest()==digest
print(json.dumps({'frozen_at_utc':manifest['frozen_at_utc'],
                  'bound_files_including_manifest':len(all_items),
                  'key_hashes':{name:sha256((root/name).read_bytes()).hexdigest() for name in
                  ['AUDIT.md','COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}}
                 ,indent=2))
