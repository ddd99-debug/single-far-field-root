"""Complete final public metadata allowlist; preserve prior snapshot attempts."""
from pathlib import Path
source=(Path(__file__).resolve().parent/'archive_nonmodel_003.py').read_text(encoding='utf-8')
assert source.count("label=='final_001'")==1
source=source.replace("label=='final_001'","label.startswith('final_')")
old="'ROLE_STATUS_003.json','ROLE_STATUS_004.json')"
assert source.count(old)==1
source=source.replace(old,"'ROLE_STATUS_003.json','ROLE_STATUS_004.json','CLOSEOUT_EVIDENCE_CHECK.json','CLOSEOUT_FINAL_CHECK.json')")
exec(compile(source,__file__,'exec'))
