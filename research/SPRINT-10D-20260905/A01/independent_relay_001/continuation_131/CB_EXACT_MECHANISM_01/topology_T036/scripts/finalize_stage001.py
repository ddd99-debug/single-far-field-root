from pathlib import Path
import json,hashlib,datetime
ROOT=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation").resolve()
OUT=ROOT/"results/c018_topology/T036"
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def put(name,obj):
 p=OUT/name
 if p.exists():raise RuntimeError("append-only conflict: "+name)
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def rr(p):return p.relative_to(ROOT).as_posix()
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
required=["RESULT.md","RESUME.md","PAUSE_HANDOFF.md","ROUTE_SELF_REVIEW.md","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd","REVIEW_COVERAGE.md","review_adjudication/FINAL_ADJUDICATION.md","ARCHIVE_SCOPE.md"]
for rel in required:
 if not (OUT/rel).is_file():raise RuntimeError("missing required "+rel)
roles=[]
for role in ("A","B","C","R1","R2"):
 c=read(OUT/f"runtime/{role}_CLOSE_001.json")
 prev=c["return"]["previous_status"]
 if not isinstance(prev,dict) or "completed" not in prev:raise RuntimeError("not actually completed before close: "+role)
 spath=OUT/(f"prompt_lineage/{role}_001_RETURN.json" if role in "ABC" else f"runtime/{role}_SPAWN_RETURN.json")
 spawn=read(spath)
 a=OUT/(f"prompt_lineage/{role}_001_ARGS.json" if role in "ABC" else f"runtime/{role}_SPAWN_ARGS.json")
 args=read(a)
 if args["model"]!="gpt-6-astra" or args["reasoning_effort"]!="ultra" or args["fork_context"] is not False:raise RuntimeError("role request mismatch")
 roles.append(dict(role=role,classification="AUTHOR" if role in "ABC" else "NONAUTHOR",agent_id=spawn["return"]["agent_id"],requested_model=args["model"],requested_effort=args["reasoning_effort"],fork_context=False,status="completed_then_normally_closed",spawn_receipt=rr(spath),close_receipt=rr(OUT/f"runtime/{role}_CLOSE_001.json"),close_sha256=h(OUT/f"runtime/{role}_CLOSE_001.json"),owned_pending_requests=0))
put("ROLE_REGISTRY.json",dict(at=now,stage="T036",roles=roles,actual_spawn_count=5,all_owned_closed=True,backend="UNKNOWN",legacy34478="UNKNOWN_UNTOUCHED",global_queue="UNKNOWN_UNTOUCHED"))
req=read(OUT/"REQUEST_RECORD_001.json")
req["at"]=now
req["lifecycle"]="all five actual completed then normally closed; final runtime inventory binds waits and closes"
put("REQUEST_RECORD.json",req)
rows=[]
for folder in ("prompt_lineage","runtime"):
 for p in sorted((OUT/folder).rglob("*")):
  if p.is_file():rows.append(dict(path=rr(p),bytes=p.stat().st_size,sha256=h(p)))
put("PROMPT_REQUEST_RETURN_INVENTORY_002.json",dict(at=now,scope="actual saved current visible prompts/args/returns only",files=rows))
packet=OUT/"review_packet002"
binding=read(packet/"FROZEN_BINDING.json")
checks=[]
for x in binding["files"]:
 p=packet/x["packet_path"];actual=h(p)
 if actual!=x["sha256"]:raise RuntimeError("packet changed "+x["packet_path"])
 checks.append(dict(path=rr(p),sha256=actual,status="MATCH"))
report_rows=[]
for role,bname in (("R1","INITIAL_REPORT_BINDING.json"),("R2","HASH_BINDING.json")):
 d=OUT/f"reviews/{role}"
 b=read(d/bname)
 for x in b.get("output_files",b.get("outputs",[])):
  p=d/x["path"]
  if h(p)!=x["sha256"]:raise RuntimeError("review output changed "+rr(p))
 expected=b.get("initial_report_sha256",b.get("initial_report",{}).get("sha256"))
 if h(d/"INITIAL_REPORT.md")!=expected:raise RuntimeError("report hash mismatch")
 report_rows.append(dict(role=role,report=rr(d/"INITIAL_REPORT.md"),sha256=expected,binding=rr(d/bname),binding_sha256=h(d/bname),scope="exact packet002; genuine Dirichlet trace; C033 full; C084 comparison full; C066 unread"))
put("REVIEW_BINDING.json",dict(at=now,packet_binding=rr(packet/"FROZEN_BINDING.json"),packet_binding_sha256=h(packet/"FROZEN_BINDING.json"),packet_checks=checks,reports=report_rows,carrying_repairs=0,service="NOT_SUBMITTED",formalization="NOT_FORMALIZED",noncarrying_author_followthrough=["M005/B008","M007","M009"]))
put("LOCAL_ONLY_INVENTORY_002.json",dict(at=now,files=[],scope="No newly created public full-text bodies, raw private app streams, account/config content or author-marked LOCAL_ONLY artifact identified in current T036 output; not a census of old workspace.",previous_inventory="LOCAL_ONLY_INVENTORY_001.json"))
put("INTEGRITY_READBACK_FINAL.json",dict(at=now,packet_match=True,review_report_output_bindings_match=True,owned_roles_completed_and_closed=True,required_outputs_present=True,mathematical_acceptance="not inferred from bytes",legacy_and_backend="UNKNOWN_UNTOUCHED"))
# Hash every current artifact except self-referential seal/checksum.
allfiles=sorted(p for p in OUT.rglob("*") if p.is_file() and p.name not in ("CHECKSUMS.sha256","FINAL_READY.json"))
# Nested original checksum manifests are themselves evidence; include them.
for sub in ("authors","reviews"):
 allfiles.extend(p for p in (OUT/sub).rglob("CHECKSUMS.sha256") if p.is_file())
allfiles=sorted(set(allfiles))
checksum=OUT/"CHECKSUMS.sha256"
if checksum.exists():raise RuntimeError("checksum already exists")
checksum.write_text("".join(h(p)+"  "+p.relative_to(OUT).as_posix()+"\n" for p in allfiles),encoding="utf-8")
for line in checksum.read_text(encoding="utf-8").splitlines():
 expected,rel=line.split("  ",1)
 if h(OUT/rel)!=expected:raise RuntimeError("postwrite mismatch "+rel)
put("FINAL_READY.json",dict(stage="CB-EXACT-MECHANISM-01",problem_id="c018_topology/T036",same_native="01a0fb2c-a632-7ac3-bb69-45d6ec7d9611",created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),safe_to_pause=True,main_turn="ready_to_return_normally; completion observed by ROOT after return",terminal_verdict="CHECKPOINT",CB="UNRESOLVED",SC="UNRESOLVED",owned_roles_completed_then_closed=5,owned_roles_pending=0,verification_requests=dict(issued=0,returned=0,pending=0,status="NOT_SUBMITTED"),legacy34478="UNKNOWN_UNTOUCHED",hidden_global_queue="UNKNOWN_UNTOUCHED",backend="UNKNOWN",goal_control="ROOT-reported paused; no lead Goal API action or resume claim",archive="ROOT-only private additive operation; not performed by lead",checksums_sha256=h(checksum),bound_artifact_count=len(allfiles),result_sha256=h(OUT/"RESULT.md"),review_binding_sha256=h(OUT/"REVIEW_BINDING.json"),role_registry_sha256=h(OUT/"ROLE_REGISTRY.json"),local_only_inventory_sha256=h(OUT/"LOCAL_ONLY_INVENTORY_002.json"),next_batch="NOT_AUTHORIZED_OR_STARTED",stop_reason="researched finite mechanism boundary with complete scoped cold adjudication; no new physical state/range"))
print(json.dumps(dict(safe_to_pause=True,artifacts=len(allfiles),roles_closed=5,checksums_sha256=h(checksum),final_ready_sha256=h(OUT/"FINAL_READY.json")),ensure_ascii=False))

