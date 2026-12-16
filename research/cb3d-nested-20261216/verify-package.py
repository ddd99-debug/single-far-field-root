"""Offline byte and record checks only. No mathematical audit, network or job launch."""
import hashlib,json
from pathlib import Path,PurePosixPath

def check(ok,message):
    if not ok: raise ValueError(message)

root=Path(__file__).resolve().parent
seen=set()
for row in (root/"SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    digest,name=row.split("  ",1)
    rel=PurePosixPath(name)
    check(not rel.is_absolute() and ".." not in rel.parts and name not in seen, name)
    seen.add(name)
    path=(root/name).resolve()
    check(root in path.parents and hashlib.sha256(path.read_bytes()).hexdigest()==digest,name)
state=json.loads((root/'STATE_DELTA.json').read_bytes())
check(state["decision"]=="INCOMPLETE — OPEN" and state["archive_state"]=="PAUSED","Pause state")
check(not any(state[k] for k in ["exact_counterexample","proof_of_general_N","old_goal_resumed","followup_started"]),"Scope")
for key,expected in state["native_line_counts"].items():
    data=(root/"native-memory"/(key+".jsonl")).read_text(encoding="utf-8").splitlines()
    check(len(data)==expected,key)
    for line in data: json.loads(line)
check(state["native_line_counts"]["verification_reports"]==0,"Unexpected report")
for row in (root/"manuscripts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    name,_,digest=row.split("\t")
    check(name in seen and hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name)
print("OK", len(seen), "files verified.",state["decision"],state["archive_state"])
