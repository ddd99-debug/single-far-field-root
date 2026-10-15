"""Final C138 archive: coherent complete public math directory, unchanged bytes.

Version 002 and its immutable snapshots remain unchanged. This version additionally
materializes reused math files in final_001 so local Markdown links remain valid.
It uses the same authenticated single-writer channel and protections.
"""
from pathlib import Path
adapter=(Path(__file__).resolve().parent/'archive_nonmodel_002.py').read_text(encoding='utf-8')
anchor="exec(compile(source,__file__,'exec'))"
assert adapter.count(anchor)==1
extra="""old_reuse="if old and all(old.get(k)==row[k] for k in ('bytes','sha256','git_blob_sha1')):"
assert source.count(old_reuse)==1
source=source.replace(old_reuse,"if old and not (label=='final_001' and logical.startswith('math/')) and all(old.get(k)==row[k] for k in ('bytes','sha256','git_blob_sha1')):")
source=source.replace("'ACTUAL_RECOVERY_PROMPT_002.txt')","'ACTUAL_RECOVERY_PROMPT_002.txt','ACTUAL_CLOSEOUT_PROMPT_003.txt')")
old_allow="    if name=='FINAL_AUTHOR_CHECK.json':return True"
new_allow="    if name=='FINAL_AUTHOR_CHECK.json' or relative.suffix.lower()=='.sha256' or name in ('FINAL_METADATA.json','identity_checks.json','python_launch_attempts.json','RESEARCH_EVENTS.jsonl','PACKET_BYTE_CHECK_002.json','RESEARCH_STATE.json','RESEARCH_STATE_002.json','ROLE_STATUS_001.json','ROLE_STATUS_002.json','ROLE_STATUS_003.json','ROLE_STATUS_004.json'):return True"
assert source.count(old_allow)==1
source=source.replace(old_allow,new_allow)
exec(compile(source,__file__,'exec'))"""
adapter=adapter.replace(anchor,extra)
exec(compile(adapter,__file__,'exec'))
