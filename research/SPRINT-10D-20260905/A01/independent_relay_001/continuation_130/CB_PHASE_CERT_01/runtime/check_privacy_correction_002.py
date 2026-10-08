from pathlib import Path
import hashlib,json,re
from datetime import datetime,timezone
P=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T035')
B=Path(__file__).resolve().parents[1]
pat=re.compile(rb'"(?:account_id|chatgpt_account_id|access_token|refresh_token|api_key|authorization|reasoning_content|chain_of_thought|model_reasoning)"\s*:',re.I)
rows=[]
for f in P.rglob('*'):
    if f.is_file():
        raw=f.read_bytes()
        if pat.search(raw): rows.append({'path':f.relative_to(P).as_posix(),'sha256':hashlib.sha256(raw).hexdigest()})
old=B/'runtime/inspect_preliminary_inventory_001.py'
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'not_final_or_a_publication_approval':True,'correction':'Preliminary001 used a literal backslash-s pattern. Its privacy-trigger absence was not authoritative. This independent corrected check uses the unchanged publication-guard expression.','original_script_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'matching_paths':rows,'raw_private_values_printed':False,'guard_changed':False}
target=B/'runtime/PRELIMINARY_PRIVACY_CORRECTION_002.json'
assert not target.exists()
target.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(out))
