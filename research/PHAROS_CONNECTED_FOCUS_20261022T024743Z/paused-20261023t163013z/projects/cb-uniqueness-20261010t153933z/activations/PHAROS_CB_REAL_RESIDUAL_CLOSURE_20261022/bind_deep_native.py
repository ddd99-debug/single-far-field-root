"""Administrative exact-string/hash comparison only."""
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
a=Path(__file__).resolve().parent
r=a.parents[1]
n=json.loads((a/"factDeep.native.json").read_text())
p=json.loads((r/"workers/closuredeep/round3_whole_gate/SUBMISSION_PAYLOAD.json").read_text())
records={}
for key in ["statement","proof"]:
    x,y=n[key],p[key]
    assert y==x+"\n",(key,"nonterminal difference")
    records[key]=dict(native_characters=len(x),submitted_characters=len(y),
      native_sha256=hashlib.sha256(x.encode()).hexdigest(),
      submitted_sha256=hashlib.sha256(y.encode()).hexdigest(),
      exact_difference="one terminal LF in submitted text")
assert n["predecessors"]==p["predecessors"]
d=dict(timestamp_utc=datetime.now(timezone.utc).isoformat(),fact_id=n["fact_id"],
   run_id="20261023T100423Z_d460c2454b59",result="PASS",
   source="fresh main native fact_get(with_proof=true)",
   compared_to="workers/closuredeep/round3_whole_gate/SUBMISSION_PAYLOAD.json",
   components=records,ordered_predecessors_exact=n["predecessors"],
   reading_scope="Main read entire bound accepted statement, native terminal verdict, complete source correction/preflight and prior entire independent advice; no new main entire proof reading claimed.")
(a/"DEEP_MAIN_NATIVE_BINDING.json").write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(d,ensure_ascii=False,indent=2))
