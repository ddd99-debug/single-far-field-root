"""Bind the sole helper-list extension; existing privacy/state guards are byte-unchanged."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
H=Path(__file__).resolve().parent
raw=(H/'curate_stage.py').read_bytes()
extension=b"'ASSEMBLY_HELPER_ADAPTATION.json',\n    'complete_partial_finalization.py', 'FINALIZATION_COMPLETION_RECEIPT.json',\n    'CURATION_PATCH_BINDING.json', 'bind_curation_patch.py'))"
original=b"'ASSEMBLY_HELPER_ADAPTATION.json'))"
assert raw.count(extension)==1
old=raw.replace(extension,original,1)
sha=lambda x:hashlib.sha256(x).hexdigest()
prior=next(r for r in json.loads((H/'ASSEMBLY_HELPER_ADAPTATION.json').read_bytes())['rows'] if r['name']=='curate_stage.py')
assert sha(old)==prior['current_sha256']
receipt={'schema':'c109-curation-helper-list-extension-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'initial_adapted_sha256':sha(old),'current_sha256':sha(raw),'only_change':'Add exact no-overwrite finalization recovery code/receipt and this binding to current-stage helper allowlist.','privacy_state_or_mathematical_gates_changed':False,'frozen_or_config_files_changed':False}
dst=H/'CURATION_PATCH_BINDING.json';assert not dst.exists()
dst.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(receipt))
