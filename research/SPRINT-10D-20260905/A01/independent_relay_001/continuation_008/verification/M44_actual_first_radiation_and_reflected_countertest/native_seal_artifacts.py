from pathlib import Path
import hashlib,json,shutil

base=Path(__file__).resolve().parent
workspace=base.parent.parent
run_id=base.name
records=base/'audit_records'
records.mkdir(exist_ok=True)
for source in (workspace/'memory'/run_id).glob('*'):
    if source.is_file():
        shutil.copyfile(source,records/source.name)
payload=json.loads((base/'verification.json').read_text(encoding='utf-8'))
assert payload['verdict']=='correct'
assert payload['verification_report']['critical_errors']==[]
assert payload['verification_report']['gaps']==[]
assert payload['repair_hints']==''
manifest=[]
for path in sorted(base.rglob('*')):
    if not path.is_file() or path==base/'CHECKSUMS.sha256' or path==base/'log.md':
        continue
    manifest.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(base).as_posix())
(base/'CHECKSUMS.sha256').write_text('\n'.join(manifest)+'\n',encoding='utf-8')
for line in manifest:
    digest,name=line.split('  ',1)
    assert hashlib.sha256((base/name).read_bytes()).hexdigest()==digest
print(json.dumps({'verification_file':str(base/'verification.json'),
                  'verdict':payload['verdict'],'stable_files_hashed':len(manifest),
                  'checksum_verification':'passed',
                  'excluded_live_file':'log.md'},indent=2))
