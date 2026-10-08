from pathlib import Path
import json,hashlib,datetime
root=Path(__file__).resolve().parents[1]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
required=["RESULT.md","RESUME.md","PAUSE_HANDOFF.md","ROUTE_SELF_REVIEW.md","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd","ROLE_REGISTRY.json","REQUEST_RECORD.json","REVIEW_BINDING.json","REVIEW_COVERAGE.md","ERRATA_AND_SCOPE.md","READ_SCOPE_001.md","READ_SCOPE_002.md","TASK_TO_RESULT.md","LOCAL_ONLY_INVENTORY_001.json","ARCHIVE_SCOPE.md","COMPUTATION_ACCOUNT.md","COMPUTATION_ACCOUNT_CLOSEOUT.md","ATTEMPTS_AND_FAILURES.md"]
for rel in required:
 if not (root/rel).is_file():raise RuntimeError("missing "+rel)
reg=json.loads((root/"ROLE_REGISTRY.json").read_text(encoding="utf-8"))
if not reg["all_owned_roles_closed"] or len(reg["roles"])!=5:raise RuntimeError("unsafe role state")
bind=json.loads((root/"REVIEW_BINDING.json").read_text(encoding="utf-8"))
for row in bind["packet_files"]+bind["reports"]+bind["scopes"]:
 if h(root/row["path"])!=row["sha256"]:raise RuntimeError("changed bound bytes "+row["path"])
for row in json.loads((root/"LOCAL_ONLY_INVENTORY_001.json").read_text(encoding="utf-8"))["files"]:
 if h(root/row["path"])!=row["sha256"]:raise RuntimeError("changed local-only "+row["path"])
checksum=root/"CHECKSUMS.sha256";marker=root/"FINAL_READY.json"
if checksum.exists() or marker.exists():raise RuntimeError("final seal already exists; never overwrite")
files=[p for p in sorted(root.rglob("*")) if p.is_file() and p not in [checksum,marker]]
lines=[h(p)+"  "+p.relative_to(root).as_posix() for p in files]
checksum.write_text("\n".join(lines)+"\n",encoding="utf-8")
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
ready={"schema":"same-native-finite-stage-final-ready-v1","problem_id":"c018_topology/T037","same_native_goal":"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611","at":now,"T0":"2026-10-08T13:27:03Z","hard_end":"2026-10-08T16:27:03Z","safe_to_pause":True,"all_owned_roles_completed_normally_closed":True,"owned_role_count":5,"owned_pending_requests":0,"service_requests":{"issued":0,"returned":0,"pending":0,"status":"NOT_SUBMITTED"},"formalization":"NOT_FORMALIZED","terminal_verdict":"CHECKPOINT","mathematical_scope":"Exact finite Pi_1 original-plane feasibility only; two independent native whole-chain audits support immutable packet001","CB":"UNRESOLVED","SC":"UNRESOLVED","full_data_pair":False,"goal_control":"ROOT_REPORTED_PAUSED_UNCHANGED_BY_LEAD; ROOT_TO_PERFORM_SUPPORTED_PAUSE_READBACK","global_backend_queue":"UNKNOWN","legacy34478":"UNKNOWN_UNTOUCHED","root_archive":"NOT_PERFORMED_BY_MATH_LEAD","automatic_next_stage":False,"checksums":{"path":"CHECKSUMS.sha256","sha256":h(checksum),"covered_files":len(files),"exclusions":["CHECKSUMS.sha256 self","FINAL_READY.json self"]},"key_bindings":[{"path":rel,"sha256":h(root/rel)} for rel in required],"reviewed_statement_sha256":h(root/"review_packet001/STATEMENT.md"),"reviewed_proof_sha256":h(root/"review_packet001/PROOF.md"),"initial_report_sha256":{"R1":h(root/"reviews/R1/INITIAL_REPORT.md"),"R2":h(root/"reviews/R2/INITIAL_REPORT.md")},"curation":"ARCHIVE_SCOPE.md and LOCAL_ONLY_INVENTORY_001.json; mathematical evidence/visible role records only, excluded public corpora stay local"}
marker.write_text(json.dumps(ready,ensure_ascii=False,indent=2),encoding="utf-8")
# Immediate complete readback; no mutable source or frozen packet edit.
for line in lines:
 expected,rel=line.split("  ",1)
 if h(root/rel)!=expected:raise RuntimeError("postseal mismatch "+rel)
reread=json.loads(marker.read_text(encoding="utf-8"))
if not reread["safe_to_pause"]:raise RuntimeError("marker readback false")
print(json.dumps({"FINAL_READY":str(marker),"sha256":h(marker),"safe_to_pause":True,"all_hashes_readback_match":True,"covered_files":len(files),"checksums_sha256":h(checksum),"at":now},ensure_ascii=False))

