from pathlib import Path
import json,hashlib,datetime
root=Path(__file__).resolve().parents[1]
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def read(rel):return json.loads((root/rel).read_text(encoding="utf-8-sig"))
def record(rel):
 p=root/rel;b=p.read_bytes()
 return {"path":rel,"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def save(rel,obj):
 p=root/rel
 if p.exists():raise RuntimeError("append-only collision: "+rel)
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf-8")
roles=[]
data=[("A","01a11bc8-32ee-7891-9a67-38d08cd9f164","A_019_CLOSE_RETURN.json"),("B","01a11bc8-3564-7e52-a869-bba92d86e0cf","B_015_CLOSE_RETURN.json"),("C","01a11bc8-37bd-7382-838b-334f487defb9","C_017_CLOSE_RETURN.json"),("R1","01a11c00-0834-79c2-8a02-9a98bea75dcd","R1_008_CLOSE_RETURN.json"),("R2","01a11c00-0c6d-75d1-8415-b07090050640","R2_008_CLOSE_RETURN.json")]
for role,agent,receipt in data:
 obj=read("prompt_lineage/"+receipt);actual=obj.get("return",obj)
 if not isinstance(actual.get("previous_status"),dict) or "completed" not in actual["previous_status"]:raise RuntimeError("not completed-close "+role)
 roles.append({"role":role,"kind":"AUTHOR" if role in "ABC" else "NONAUTHOR_REVIEWER","agent_id":agent,"model":"gpt-6-astra","reasoning_effort":"ultra","fork_context":False,"status":"COMPLETED_NORMALLY_CLOSED","receipt":record("prompt_lineage/"+receipt),"actual_previous_status":actual["previous_status"],"descendants":0})
save("ROLE_REGISTRY.json",{"at":now,"problem_id":"c018_topology/T037","same_native_goal":"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611","roles":roles,"peak_including_lead":4,"authors":3,"reviewers":2,"all_owned_roles_closed":True,"owned_services":{"issued":0,"returned":0,"pending":0},"provider_backend":"UNKNOWN","global_queue":"UNKNOWN","legacy34478":"UNKNOWN_UNTOUCHED","goal_control":"ROOT_REPORTED_PAUSED_NO_LEAD_LIFECYCLE_ACTION"})
requests=[];counts={"spawn":0,"send":0,"wait":0,"close":0,"other_args":0}
for p in sorted((root/"prompt_lineage").glob("*.json")):
 if "ARGS" not in p.name:continue
 obj=json.loads(p.read_text(encoding="utf-8-sig"));args=obj.get("args",obj)
 kind="other_args"
 if "agent_type" in args or "fork_context" in args:kind="spawn"
 elif "targets" in args:kind="wait"
 elif "target" in args:kind="send" if "message" in args or "items" in args else "close"
 counts[kind]+=1
 requests.append({**record(p.relative_to(root).as_posix()),"request_kind":kind,"requested_model":args.get("model"),"reasoning_effort":args.get("reasoning_effort"),"target":args.get("target")})
# A_018 wait was actually saved as one combined actual record, not a pre-dispatch ARGS file.
requests.append({**record("prompt_lineage/A_018_WAIT_ACTUAL_RECORD.json"),"request_kind":"wait","record_timing":"args held before call; combined file saved after return"})
counts["wait"]+=1
save("REQUEST_RECORD.json",{"at":now,"counts_of_saved_actual_requests":counts,"requests":requests,"scope":"visible current-stage native requests; not hidden backend retries or full app transcript","lineage_inventory":[record(p.relative_to(root).as_posix()) for p in sorted((root/"prompt_lineage").rglob("*")) if p.is_file()]})
binding={"at":now,"packet":"review_packet001","packet_files":[record(p.relative_to(root).as_posix()) for p in sorted((root/"review_packet001").iterdir()) if p.is_file()],"reports":[record("reviews/R1/INITIAL_REPORT.md"),record("reviews/R2/INITIAL_REPORT.md")],"scopes":[record("reviews/R1/BINDING.json"),record("reviews/R1/READ_SCOPE.json"),record("reviews/R1/EXPOSURE.json"),record("reviews/R2/BINDING.json"),record("reviews/R2/READ_SCOPE.json"),record("reviews/R2/EXPOSURE.json"),record("reviews/R2/REVIEW_FREEZE.json")],"first_reports_independent":True,"carrying_repair":"NONE","later_author_note":{"file":record("author_clarifications/PULLBACK_MASS_001.md"),"not_exposed_before_first_reports":True,"not_claimed_separately_reviewed":True},"service":"NOT_SUBMITTED","formalization":"NOT_FORMALIZED"}
save("REVIEW_BINDING.json",binding)
save("STATE_DELTA.json",{"problem_id":"c018_topology/T037","predecessor":"c018_topology/T036","same_native_goal":"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611","T0":"2026-10-08T13:27:03Z","hard_end":"2026-10-08T16:27:03Z","at":now,"terminal_verdict":"CHECKPOINT","correctness":"SCOPED_FINITE_THEOREM_SUPPORTED_BY_TWO_INDEPENDENT_NATIVE_AUDITS","novelty":"TARGETED_INCREMENT_ONLY_WORLD_CORPUS_FIRSTNESS_UNKNOWN","new_physical_state":"EXACT_PI_1_FINITE_OUTPUT_MATCH_ORIGINAL_UNIT_PLANE_IN_FIXED_K_FOUR","full_data_pair":False,"full_residual_near_root":False,"same_K_Pi2_feasibility":"UNPROVED","CB":"UNRESOLVED","SC":"UNRESOLVED","service":"NOT_SUBMITTED","formalization":"NOT_FORMALIZED","first_open_arrow":"Actual Pi_2 feasibility or source-specific finite separation on Pi_1-zero set in SAME fixed K_four(a)","unique_next_decision":"Preserve finite theorem; only if separately authorized test that fixed-family next-output question","automatic_next_stage":False,"goal_lifecycle_changed":False,"git_publication_changed":False,"old_records_changed":False,"owned_pending":0,"unknown_legacy_global":"UNKNOWN_UNTOUCHED"})
print(json.dumps({"at":now,"roles":len(roles),"all_closed":True,"request_counts":counts,"outputs":["ROLE_REGISTRY.json","REQUEST_RECORD.json","REVIEW_BINDING.json","STATE_DELTA.json"]},ensure_ascii=False))

