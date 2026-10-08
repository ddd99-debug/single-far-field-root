from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
P=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T033")
O=Path(__file__).with_name("ROOT_COLD_BINDING_CHECK_001.json")
assert not O.exists()
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(root,row):
 b=(root/row["path"]).read_bytes()
 return {"path":row["path"],"bytes":len(b),"sha256":sha(b),"matches":len(b)==row["bytes"] and sha(b)==row["sha256"]}
out={"observed_utc":datetime.now(timezone.utc).isoformat(),"operation":"read-only exact binding comparison; proof reading is separate","roles":[]}
for role in ("R1","R2","R3"):
 r=P/"final_reviews"/role
 bind=json.loads((r/"INITIAL_BINDING.json").read_bytes())
 inputs=bind.get("input_files",bind.get("frozen_inputs"))
 arts=bind.get("review_artifacts",bind.get("review_artifacts_before_binding",bind.get("review_evidence")))
 ii=[check(P/"final_candidate002",v) for v in inputs]
 aa=[check(r,v) for v in arts]
 scope=json.loads((r/"READ_SCOPE.json").read_bytes())
 semantic=[{"path":v["path"],"status":v["status"],"hash_match":sha((P/"final_candidate002"/v["path"]).read_bytes())==v["sha256"],"unread_ranges":v.get("unread_ranges"),"ranges":v.get("read_ranges",v.get("full_ranges"))} for v in scope["files"]]
 out["roles"].append({"role":role,"freeze":bind["frozen_utc"],"input_count":len(ii),"artifact_count":len(aa),"all_inputs_match":all(v["matches"] for v in ii),"all_artifacts_match":all(v["matches"] for v in aa),"mismatches":[v for v in ii+aa if not v["matches"]],"report":next(v for v in aa if v["path"]=="INITIAL_REPORT.md"),"read_scope_records":semantic,"role_completion":"Must separately observe native completed/normal-close receipt; file binding is not process completion"})
assert all(r["all_inputs_match"] and r["all_artifacts_match"] for r in out["roles"])
O.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"observed_utc":out["observed_utc"],"roles":[{k:v for k,v in r.items() if k!="read_scope_records"} for r in out["roles"]]},ensure_ascii=False))

