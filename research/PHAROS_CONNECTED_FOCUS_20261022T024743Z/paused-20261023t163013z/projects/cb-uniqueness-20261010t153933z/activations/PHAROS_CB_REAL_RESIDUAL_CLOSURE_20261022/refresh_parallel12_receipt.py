"""Administrative receipt only: targeted process/document readback, no mathematics."""
import json, os, subprocess
from pathlib import Path
from datetime import datetime, timezone

root=Path(__file__).resolve().parents[2]
act=root/"activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022"
packet=root/"materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/parallel12-20261023T084318Z"
now=datetime.now(timezone.utc).isoformat()
ack=json.loads((packet/"MAIN_ACK.json").read_text())
def proc(pid):
    if not pid: return None
    p=subprocess.run(["ps","-p",str(pid),"-o","pid=,ppid=,stat=,comm="],capture_output=True,text=True)
    return p.stdout.strip() or None
workers=[
 ("stage11r2a","R32 sole whole initial full-source real-price consumer gate","TASK_stage11r2a_full_source_price_gate.md"),
 ("stage11n","N58 entire finite handoff consumer preflight; no gate release","TASK_stage11n_handoff_preflight.md"),
 ("stage11r2b","R47 actual cavity accessibility and complete drilled-domain continuation","TASK_stage11r2b_actual_cavity_continuation.md"),
 ("closureprice","R2 complete updated finite-h real-source representation and relative remainder","TASK_closureprice_exact_updated_source.md"),
 ("closureadjoint","R2 actual radiating-annihilator backscatter/source estimate","TASK_closureadjoint_radiating_bound.md"),
 ("closuredeep","R4 common deep continuation under actual ordinary outer profile","TASK_closuredeep_moving_outer_domain.md"),
]
helpers=[
 ("sub65","primary method for actual moving-outer common deep continuation","helper_moving_deep_primary_method"),
 ("sub66","actual nonlinear phase actuator versus Holder cumulative budgets","helper_phase_actuator_budget"),
 ("sub67","whole final N57 composite source-to-ordinary receiver proof","helper_n57_final_whole"),
 ("sub68","undivided physical phase transport and real correction mechanism","helper_undivided_phase_transport"),
 ("sub69","actual-target near-annihilator price versus cumulative geometry","helper_actual_near_annihilator_price"),
 ("sub70","coupled analytic outer cancellation of full-domain obstruction","helper_coupled_analytic_cancellation"),
]
wr=[]
for name,task,filename in workers:
    home=root/"workers"/name
    st=json.loads((home/".status.json").read_text())
    pid=int((home/".pid").read_text()) if (home/".pid").exists() else st.get("pid")
    p=proc(pid)
    wr.append(dict(actor=name,task=task,task_file=str((act/filename).relative_to(root)),
        round=st.get("round"),native_state=st.get("state"),loop_pid=pid,process_alive=bool(p),
        process_readback=p,task_readback_exact=(act/filename).read_bytes()==(home/"TASK.md").read_bytes(),
        model="gpt-6-astra",effort="max",latest_completed_report=st.get("latest_report")))
hr=[]
for name,task,stem in helpers:
    pid=int((act/(stem+".pid")).read_text())
    p=proc(pid)
    child=subprocess.run(["pgrep","-P",str(pid)],capture_output=True,text=True).stdout.split()
    children=[proc(int(i)) for i in child]
    log=(act/(stem+".launch.log")).read_text()
    native=[line.split("[pharos sub] log:",1)[1].strip() for line in log.splitlines() if "[pharos sub] log:" in line]
    hr.append(dict(actor=name,task=task,launcher_pid=pid,process_alive=bool(p),
       process_readback=p,direct_child_processes=children,home="subagents/"+name,
       prompt_file=str((act/(stem+".txt")).relative_to(root)),
       native_launch_log=str((act/(stem+".launch.log")).relative_to(root)),native_actor_log=native[-1] if native else None))
counts=dict(workers_alive=sum(w["process_alive"] for w in wr),helpers_alive=sum(h["process_alive"] for h in hr))
counts["combined_alive"]=sum(counts.values())
ack.update(timestamp_utc=now,record_updated_utc=now,actual_workers=wr,actual_helpers=hr,actual_counts=counts,
    next_control_utc="2026-10-23T11:04:10Z",next_macro_utc="2026-10-23T14:34:10Z",
    pending_slots=[dict(actor=x["actor"],reason="natural return; receive complete report before same-home continuation") for x in wr+hr if not x["process_alive"]],
    preserved_inflight_workers=["stage11n N58","stage11r2b R47","closureprice R2","closureadjoint R2"],
    latest_reception_gm="bbc4d94362fa6afe",latest_checkpoint="checkpoints/cb-uniqueness-20261010t153933z_2610231034.md",
    latest_control="CONTROL_20261023T103410Z.md")
ack["verification"].update(new_gate_authorized=True,authorized_scope="stage11r2a R32 ONLY: entire full-source real-price consumer, at most one submission",
   state="deep R3 accepted b0d83d237e1e7fff; sole R32 price consumer released",release_file=str((act/"PRICE_GATE_RELEASE.json").relative_to(root)),
   latest_accepted_fact_id="b0d83d237e1e7fff",latest_accepted_run="20261023T100423Z_d460c2454b59")
if counts["workers_alive"]==6 and counts["helpers_alive"]==6:
    ack["last_full_capacity_observed_utc"]=now
    ack["state"]="ACTIVE_6_WORKERS_6_NATIVE_HELPERS_CONFIRMED"
receipt="10:07 main fully received final price/N56 whole, P1 application and late-method/renewal reports; GM2f4cf93775acaf29; all six reused homes have distinct next tasks"
if receipt not in ack["completed_helpers_received"]:
    ack["completed_helpers_received"].append(receipt)
snapshot=dict(timestamp_utc=now,workers=wr,helpers=hr,actual_counts=counts)
(packet/"PROCESS_READBACK.json").write_text(json.dumps(snapshot,ensure_ascii=False,indent=2)+"\n")
(packet/"MAIN_ACK.json").write_text(json.dumps(ack,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(dict(timestamp_utc=now,actual_counts=counts,pending_slots=ack["pending_slots"],all_tasks_exact=all(w["task_readback_exact"] for w in wr),helper_native_logs=[h["native_actor_log"] for h in hr]),ensure_ascii=False,indent=2))
