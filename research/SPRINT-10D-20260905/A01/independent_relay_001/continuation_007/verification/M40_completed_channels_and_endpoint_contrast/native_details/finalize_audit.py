"""Freeze verification memory and checksum the completed run's audit artifacts."""
from pathlib import Path
import hashlib,json,shutil

root=Path(__file__).resolve().parent
workspace=root.parent.parent
payload=json.loads((root/'verification.json').read_text(encoding='utf-8'))
assert set(payload)=={'verification_report','verdict','repair_hints'}
assert payload['verdict']=='correct'
assert payload['verification_report']['critical_errors']==[]
assert payload['verification_report']['gaps']==[]
assert payload['repair_hints']==''
required=('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','carrying_audit.md','transfer_audit.md','replay_comparison.json')
for name in required:assert (root/name).is_file(),name
snapshot=root/'memory_snapshot'
snapshot.mkdir(exist_ok=True)
for source in (workspace/'memory'/root.name).glob('*'):
    if source.is_file():shutil.copyfile(source,snapshot/source.name)
records=[]
for path in sorted(root.rglob('*')):
    if not path.is_file() or path.name in ('CHECKSUMS.sha256','log.md'):continue
    records.append((hashlib.sha256(path.read_bytes()).hexdigest(),path.relative_to(root).as_posix()))
manifest=''.join(f'{digest}  {name}\n' for digest,name in records)
(root/'CHECKSUMS.sha256').write_text(manifest,encoding='utf-8')
for digest,name in records:
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
print(json.dumps({'verification_written':str(root/'verification.json'),'verdict':payload['verdict'],'manifest_files':len(records),'checksums_verified':True,'mutable_controller_log_excluded':'log.md'},indent=2))
