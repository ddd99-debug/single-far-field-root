"""Package only explicitly listed public research receipts byte-for-byte.
No private native logs, transcript, Goal objective or credentials are included.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re
M=Path(chr(92)*2+"?"+chr(92)+str(Path(__file__).resolve().parent))
names=[
"BUILD_CHECKPOINT_001_LOG.json","BUILD_CHECKPOINT_002_LOG.json","BUILD_CHECKPOINT_003_LOG.json","BUILD_CHECKPOINT_004_LOG.json","BUILD_CHECKPOINT_005_LOG.json",
"FAILED_PATHS_001.json","FAILED_PATHS_002.json","FAILED_PATHS_003.json","FAILED_PATHS_004.json","FAILED_PATHS_005.json",
"FINAL_SAVE_VALIDATION_005.json","FREEZE_PREPARATION_020.json","SUPPORT_FAMILY_021_EXACT_LOG.json",
"TOOL_RECEIPTS_001.json","TOOL_RECEIPTS_002.json","TOOL_RECEIPTS_003.json","UPDATE_CHECKPOINT_005_LOG.json"]
dest=M/"ADDITIONAL_PUBLIC_RECEIPTS_MAP.json"
assert not dest.exists()
bad=re.compile(rb'(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|"(?:developerInstructions|systemInstructions|chain_of_thought|reasoning_content|encrypted_content|access_token|refresh_token|password)"\s*:',re.I)
rows=[]
for name in names:
    raw=(M/name).read_bytes()
    assert not bad.search(raw)
    json.loads(raw.decode("utf-8-sig"))
    rows.append({"original_path":name,"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"source_utf8":raw.decode("utf-8")})
data={"at":datetime.now(timezone.utc).isoformat(),"activation":"C145_20261017T013338Z","scope":"Explicit public mathematical failure/freeze and operational receipts omitted by the generic filename filter; exact original UTF-8 bytes retained here. No new mathematical verdict.","reproduction":"For each record, encode source_utf8 as UTF-8 without newline translation, and compare bytes and SHA-256. Original local records are unchanged.","excluded":"All owned_stdout/owned_stderr files, hidden instructions, private transcripts and complete Goal text remain excluded.","records":rows}
b=(json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
with dest.open("xb") as f:f.write(b)
parsed=json.loads(dest.read_bytes())
for row in parsed["records"]:
    b=row["source_utf8"].encode("utf-8")
    assert len(b)==row["bytes"] and hashlib.sha256(b).hexdigest()==row["sha256"]
print(json.dumps({"file":str(dest),"records":len(rows),"all_reconstructed_bytes_equal":True,"mathematical_acceptance_added":False}))

