"""Strict hashes for stable lane artifacts; runner-owned live state is excluded."""
from pathlib import Path
import hashlib,json,datetime
ROOT=Path.cwd().resolve();PID="relay001/continuation_016_mixed_lower"
OUT=ROOT/"results"/PID;LOG=ROOT/"logs"/PID;target=OUT/"CHECKSUMS.sha256"
rejected=OUT/"archive"/"CHECKSUMS.rejected.locked-native-log.sha256"
if target.exists():
    if rejected.exists():raise FileExistsError(rejected)
    rejected.write_bytes(target.read_bytes())
excluded={LOG/"native.log",LOG/"launch.lock",LOG/"run_status.json",target}
report={"kind":"CHECKSUM_MANIFEST_REPAIR_AND_EXCLUSIONS","timestamp_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"rejected_manifest":str(rejected.relative_to(ROOT)).replace("\\","/"),"failure_tool_chunk":"12fac5","observed_error":"Get-FileHash cannot access native.log because another process holds it; PowerShell nonterminating failure permitted a stale hash. The rejected manifest is not authoritative.","excluded":[{"path":str(p.relative_to(ROOT)).replace("\\","/"),"reason":"current manifest self-reference" if p==target else "live runner-owned operational file, not generated mathematical evidence"} for p in sorted(excluded)],"all_generated_proof_code_and_math_logs_included":True}
rep=LOG/"checksum_audit.json"
if rep.exists():raise FileExistsError(rep)
rep.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
roots=[OUT,LOG,ROOT/"memory"/PID,ROOT/"data"/(PID+".refs")]
files={p.resolve() for d in roots for p in d.rglob("*") if p.is_file()}
files.update({ROOT/"AGENTS.md",ROOT/"data"/(PID+".md")})
files=sorted(files-excluded)
assert all(p.is_relative_to(ROOT) for p in files)
lines=[]
for p in files:
    lines.append(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+str(p.relative_to(ROOT)).replace("\\","/"))
target.write_text("\n".join(lines)+"\n",encoding="utf-8")
for line in target.read_text().splitlines():
    digest,rel=line.split("  ",1)
    assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest,rel
print(json.dumps({"stable_files_hashed_and_rechecked":len(lines),"excluded_runner_paths":3,"manifest":str(target.relative_to(ROOT)).replace("\\","/"),"manifest_sha256":hashlib.sha256(target.read_bytes()).hexdigest(),"rejected_initial_manifest_retained":True},indent=2))

