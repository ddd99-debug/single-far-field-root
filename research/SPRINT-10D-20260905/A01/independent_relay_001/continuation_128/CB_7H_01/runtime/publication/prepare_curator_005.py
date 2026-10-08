"""Prepare an unexecuted tighter task-source allowlist; preserve every old helper."""
from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
H=Path(__file__).resolve().parent
src=H/'curate_cb_7h_01_004.py'
dst=H/'curate_cb_7h_01_005.py'
assert not dst.exists()
old=src.read_bytes()
text=old.decode('utf-8')
needle="for folder in ('topology_T033', 'execution_evidence', 'web_task', 'PROMPT_LINEAGE', 'dependencies'):\n    paths.extend((B / folder).rglob('*'))"
replacement="""for folder in ('topology_T033', 'execution_evidence', 'PROMPT_LINEAGE', 'dependencies'):
    paths.extend((B / folder).rglob('*'))
# The raw GitHub HTTP body and event stream remain local. Exact TASK/MANIFEST
# and reviewed GET receipts, not the whole transport directory, are authorized.
allowed_web_task_names = {'TASK.md', 'MANIFEST.json', 'MANIFEST_VERIFIED.json',
                         'INPUT_READ_RECEIPT.json', 'READ_ADAPTER_PROVENANCE.json',
                         'read_fixed_task.py'}
assert set(manifest['web_task_documents']).issubset(allowed_web_task_names)
assert {'TASK.md','MANIFEST.json','MANIFEST_VERIFIED.json','INPUT_READ_RECEIPT.json'}.issubset(set(manifest['web_task_documents']))
for name in manifest['web_task_documents']:
    src = B / 'web_task' / name
    assert src.is_file() and src.parent == B / 'web_task'
    paths.append(src)"""
assert text.count(needle)==1
text=text.replace(needle,replacement)
dst.write_text(text,encoding='utf-8',newline='\n')
sha=lambda b:hashlib.sha256(b).hexdigest()
assert src.read_bytes()==old
receipt={'recorded_utc':datetime.now(timezone.utc).isoformat(),'source':src.name,'source_sha256':sha(old),'target':dst.name,'target_sha256':sha(dst.read_bytes()),'change':'Replace whole web_task recursive inclusion with exact reviewed raw TASK/MANIFEST and safe GET receipt allowlist. All HTTP bodies/events stay local; old files retained.','privacy_guard_weakened':False,'mathematical_source_changed':False,'remote_writes':0,'curator_executed':False}
(H/'CURATOR_ADAPTATION_005.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt,ensure_ascii=False))
