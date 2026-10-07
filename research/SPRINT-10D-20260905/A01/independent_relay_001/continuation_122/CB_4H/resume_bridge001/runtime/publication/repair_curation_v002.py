"""Preserve the failed archive reader; repair blank-line parsing only."""
from pathlib import Path
from datetime import datetime, timezone
import ast, hashlib, json

H=Path(__file__).resolve().parent
B=H.parents[1]
old=H/'curate_bridge.py'
new=H/'curate_bridge_v002.py'
raw=old.read_bytes()
source=raw.decode('utf-8')
before="b=src.read_bytes();check(dest,b);assert not dest.exists(),str(dest)"
after="b=src.read_bytes();check(dest,b)\n    if dest.exists():\n        assert dest.read_bytes()==b,'Existing partial archive differs: '+str(dest)\n        return {'source':str(src),'archive':dest.relative_to(B).as_posix(),'bytes':len(b),'sha256':sha(b)}"
assert source.count(before)==1
source=source.replace(before,after)
before="for line in b.splitlines():\n            event=json.loads(line)"
after="for line in b.splitlines():\n            if not line.strip():continue  # validate records; preserve every original byte\n            event=json.loads(line)"
assert source.count(before)==1
source=source.replace(before,after)
ast.parse(source)
assert not new.exists()
new.write_text(source,encoding='utf-8',newline='\n')
assert old.read_bytes()==raw
N=Path(json.loads((B/'BOUNDARY.json').read_bytes())['native_results'])
logs=[]
for f in N.rglob('IMMEDIATE_CONCLUSIONS.jsonl'):
    data=f.read_bytes();lines=data.splitlines()
    entries=[json.loads(line) for line in lines if line.strip()]
    assert all(isinstance(row,dict) for row in entries)
    logs.append({'native_relative':f.relative_to(N).as_posix(),'sha256':hashlib.sha256(data).hexdigest(),'records':len(entries),'blank_lines':sum(not line.strip() for line in lines),'source_changed':False})
record={'recorded_utc':datetime.now(timezone.utc).isoformat(),'failed_reader':'runtime/publication/curate_bridge.py','actual_exit_code':1,'actual_error':'json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)','partial_archive_copies':36,'classification':'ARCHIVE_FORMAT_READ_ERROR_NOT_MATHEMATICAL_REJECTION','repair':'Validate nonblank JSON records while copying the original whole file byte-exact. Existing partial copies must be byte-equal; never overwrite.','old_reader_sha256':hashlib.sha256(raw).hexdigest(),'new_reader_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'raw_logs':logs,'frozen_math_or_prompt_bytes_modified':False,'shared_service_or_permissions_changed':False}
err=B/'execution_evidence/ARCHIVE_CURATION_ERROR_AND_REPAIR.json'
assert not err.exists()
err.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
manifest_path=H/'ROOT_FINAL_MANIFEST.json'
manifest=json.loads(manifest_path.read_bytes())
manifest['publication_sources'].extend(['runtime/publication/repair_curation_v002.py','runtime/publication/curate_bridge_v002.py'])
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(record,ensure_ascii=False,indent=2))
