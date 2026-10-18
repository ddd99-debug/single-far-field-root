"""Nonmodel finite closeout audit and public evidence packaging; no model/Goal/network call."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, re
from hard_stop_watchdog import process_time
A=Path(chr(92)*2+"?"+chr(92)+str(Path(__file__).resolve().parents[1]))
R=A/"runtime"; M=A/"native/generation/results/c145"; C=R/"controller"
def load(p): return json.loads(p.read_bytes().decode("utf-8-sig"))
def now(): return datetime.now(timezone.utc).isoformat()
def fp(b): return {"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def save_once(p,v):
    b=(json.dumps(v,ensure_ascii=False,indent=2)+"\n").encode()
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("xb") as f:f.write(b)
def copy_once(src,dst):
    b=src.read_bytes();dst.parent.mkdir(parents=True,exist_ok=True)
    with dst.open("xb") as f:f.write(b)
    assert dst.read_bytes()==b
k=load(A/"RUN_CONTRACT.json"); reg=load(R/"ROLE_REGISTRY.json")
done=load(C/"MAIN_LAST_RETURN.json"); stop=load(C/"STOP_EVIDENCE.json")
assert done["turn"]["status"]=="completed" and done["turn"]["error"] is None
assert stop["reason"]=="COORDINATOR_CLOSEOUT_AFTER_COMPLETED_AUTHOR" and stop["known_turn_id"] is None
assert reg["native_verifications_inflight"]==0
observations=[]
for role in reg["roles"]:
    assert role["state"] in ("completed","stopped","not_started")
    for p in role.get("owned_processes",[]):
        actual=process_time(p["pid"])
        same=actual==p["creation_time_100ns"]
        observations.append({"role":role["role"],"recorded_pid":p["pid"],"expected_creation_100ns":p["creation_time_100ns"],"observed_creation_100ns":actual,"same_owned_process_alive":same})
        assert not same, "Owned process remains; do not close watchdog"
goal=load(R/"OLD_GOAL_AFTER_READONLY.json")
before=load(C/"OLD_GOAL_BEFORE_METADATA.json")
assert goal["goal_status"]=="paused" and before["status"]=="paused"
assert goal["objective_sha256"]==before["objective_sha256"]
assert goal["goal_metadata"]["updatedAt"]==before["updatedAt"]
copy_once(R/"OLD_GOAL_AFTER_READONLY.json",C/"OLD_GOAL_AFTER_METADATA.json")
copy_once(R/"COORDINATOR_CLOSEOUT_DECISION_001.json",M/"COORDINATOR_CLOSEOUT_DECISION_001.json")
copy_once(R/"observe_old_goal_final_001.py",M/"ops_final_001/observe_old_goal_final_001.py")
rows=[]
for line in (M/"CHECKSUMS.sha256").read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():continue
    match=re.fullmatch(r"([0-9a-fA-F]{64})\s+(.+)",line)
    assert match, "Unknown author checksum format"
    rel=match[2]
    assert ".." not in Path(rel).parts
    b=(M/rel).read_bytes()
    assert hashlib.sha256(b).hexdigest()==match[1].lower(), "Author final checksum mismatch: "+rel
    rows.append({"path":rel,**fp(b)})
save_once(M/"FINAL_BYTE_AUDIT.json",{"at":now(),"activation":k["run_id"],"purpose":"Final author checksum audit; not mathematical validation","checked_files":rows,"all_equal":True,"old_packets_changed":False})
ops=[]
names=["TOOL_RECEIPTS_001.json","TOOL_RECEIPTS_002.json","TOOL_RECEIPTS_003.json","SUPPORT_FAMILY_021_EXACT_LOG.json","FREEZE_PREPARATION_020.json","BUILD_CHECKPOINT_005_LOG.json"]
names+=sorted(p.name for p in M.glob("FAILED_PATHS_*.json"))
for name in names:
    p=M/name
    if p.exists():
        b=p.read_bytes()
        ops.append({"original_path":name,**fp(b),"document":json.loads(b.decode("utf-8-sig"))})
save_once(M/"FINAL_OPERATIONAL_RECEIPT.json",{"at":now(),"activation":k["run_id"],"purpose":"Complete public operational failures, arithmetic-only receipt, author freeze and route-failure records; no extra acceptance","records":ops,"no_hidden_transcript":True,"no_retry_of_denied_tools":True})
state={"at":now(),"activation":k["run_id"],"T0_utc":k["T0_utc"],"original_hard_end_utc":k["hard_end_utc"],"deadline_changed":False,"native_author":done,"controller_stop":stop,"native_verification_inflight":0,"owned_process_observations":observations,"old_goal_readonly":goal,"quota_last_observed":load(C/"LATEST_QUOTA.json"),"research_status":"STOPPED_AT_BOUNDED_MECHANISM_CHECKPOINT","T_QN":"UNRESOLVED","general_CB":"UNRESOLVED","original_pair_exclusion":False,"native_acceptance_scope":"Only frozen001-003; author017+ and coordinator diagnostics are not accepted","outer_coordinator":"closeout only; no new research or review","provider_cancellation":"UNKNOWN; completed-turn receipts are available","no_C146":True,"no_automatic_resume":True}
save_once(M/"FINAL_PROCESS_STATE.json",state)
save_once(R/"WATCHDOG_CLOSE.json",{"activation_id":k["run_id"],"at":now(),"reason":"All registered native model roles completed/stopped; exact process identities observed absent; manual safe final archive underway"})
print(json.dumps({"at":now(),"author_completed":done["at"],"owned_processes_alive":0,"native_verification_inflight":0,"old_goal":"paused","checked_author_files":len(rows),"public_operational_records":len(ops),"watchdog_close_requested":True,"model_calls":0,"Goal_mutations":0}))

