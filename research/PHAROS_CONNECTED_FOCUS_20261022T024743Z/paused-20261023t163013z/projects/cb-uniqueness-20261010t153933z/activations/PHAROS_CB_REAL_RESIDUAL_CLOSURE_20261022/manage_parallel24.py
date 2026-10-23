"""Administrative native provisioning/launch and process receipt. No mathematical computation."""
import json, os, subprocess, sys, time
from pathlib import Path
from datetime import datetime, timezone
from pharos.execution import layout as L, scaffold as S
from pharos import codex
root=Path(__file__).resolve().parents[2]
act=root/"activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022"
packet=root/"materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/parallel24-20261023T103738Z"
roster_path=act/"parallel24_roster.json"
roster=json.loads(roster_path.read_text())
def now(): return datetime.now(timezone.utc).isoformat()
def readproc(pid):
    if not pid: return None
    p=subprocess.run(["ps","-p",str(pid),"-o","pid=,ppid=,stat=,comm="],capture_output=True,text=True)
    line=p.stdout.strip()
    if not line or line.split()[2].startswith("Z"): return None
    return line
def activity(logpath):
    if not logpath or not Path(logpath).exists(): return {"research_activity_observed":False}
    path=Path(logpath);body=path.read_text(errors="replace");tail=body[-12000:]
    fatal="ERROR: Your access token could not be refreshed" in tail or "ERROR: unexpected status 401" in tail
    return {"public_log":str(path.relative_to(root)),"log_bytes":path.stat().st_size,"log_modified_utc":datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).isoformat(),"successful_tool_results":body.count("succeeded in"),"terminal_auth_failure":fatal,"research_activity_observed":body.count("succeeded in")>0 and not fatal}
def snapshot():
    ws=[]; hs=[]
    for w in roster["workers"]:
        home=root/"workers"/w["actor"]; sf=home/".status.json"; pf=home/".pid"
        st=json.loads(sf.read_text()) if sf.exists() else {}
        pid=int(pf.read_text()) if pf.exists() else None
        p=readproc(pid)
        task=root/w["task_file"]
        exact=task.exists() and (home/"TASK.md").exists() and task.read_bytes()==(home/"TASK.md").read_bytes()
        ws.append({**w,"loop_pid":pid,"process_alive":bool(p),"process_readback":p,"native_state":st.get("state"),"native_round":st.get("round"),"task_readback_exact":exact,"activity":activity(home/"logs"/("round_"+str(st.get("round"))+".log"))})
    for h in roster["helpers"]:
        pf=act/(h["stem"]+".pid"); lf=act/(h["stem"]+".launch.log")
        pid=int(pf.read_text()) if pf.exists() else None
        p=readproc(pid); log=lf.read_text() if lf.exists() else ""
        logs=[x.split("[pharos sub] log:",1)[1].strip() for x in log.splitlines() if "[pharos sub] log:" in x]
        native=logs[-1] if logs else None
        actor=Path(native).parent.parent.name if native else h.get("actor")
        if actor: h["actor"]=actor
        children=subprocess.run(["pgrep","-P",str(pid)],capture_output=True,text=True).stdout.split() if p else []
        child_procs=[readproc(int(c)) for c in children]
        hs.append({**h,"launcher_pid":pid,"process_alive":bool(p),"process_readback":p,"direct_child_processes":child_procs,"native_actor_log":native,"prompt_file":str((act/(h["stem"]+".txt")).relative_to(root)),"activity":activity(native),"complete_report_exists":(act/h["output"]).exists()})
    wc=sum(x["process_alive"] and x.get("count_as_research",True) for x in ws);hc=sum(x["process_alive"] for x in hs)
    ack={"instruction_id":roster["instruction_id"],"timestamp_utc":now(),"owned_goal_id":roster["goal_id"],"goal_status":"active","goal_readback_utc":"2026-10-23T10:46:43Z","chosen_mix":{"workers":8,"native_helpers":16,"total_excluding_main_and_verifier":24},"actual_counts":{"workers_alive":wc,"helpers_alive":hc,"combined_alive":wc+hc},"actual_workers":ws,"actual_helpers":hs,"pending_slots":[{"actor":x.get("actor"),"task":x["task"],"reason":"not currently live; planned native launch or natural return awaiting received follow-up"} for x in ws+hs if not x["process_alive"]],"verification":{"count":1,"port":8191,"sole_authorized_gate":"stage11r2a R32 whole source price; no other releases","accepted_first_H":"ac6edaca56e3ddfa","accepted_deep_domain":"b0d83d237e1e7fff"},"actual_capacity_limit":None,"state":"ACTIVE_TARGET24_CONFIRMED" if wc+hc==24 else "EXPANDING_OR_REPLENISHING_ACTUAL_ROLES","model_account":"unchanged gpt-6-astra model; user-selected current local authenticated account","protected":{"two_dimensional":"paused/stopped","old_goals":"unchanged","new_goal":False,"new_publication":False},"next_control_utc":"2026-10-23T11:04:10Z","next_macro_utc":"2026-10-23T14:34:10Z","latest_checkpoint":"checkpoints/cb-uniqueness-20261010t153933z_2610231034.md","allocation_record":str((act/"PARALLEL24_ALLOCATION.md").relative_to(root)),"guidance_receipt_gm":"2fae92d3788bb163"}
    if (act/"BUDGET_GATE_RELEASE.json").exists():
        ack["verification"].update(sole_authorized_gate="stage11r2a R33 entire cumulative geometry/PDE limit, at most one submission",previous_price_gate="terminal accepted 34fbf721b9d4334b",latest_accepted_fact_id="34fbf721b9d4334b",release_file=str((act/"BUDGET_GATE_RELEASE.json").relative_to(root)))
    ack["latest_helper_reception_gm"]="a6ad4c082006e4b8"
    if (act/"CAVITY_GATE_RELEASE.json").exists():
        ack["verification"].update(sole_authorized_gate="stage11r2a R34 ENTIRE actual cavity R47 consumer, at most one submission",previous_budget_gate="terminal accepted 51343c4890a489e9",latest_accepted_fact_id="51343c4890a489e9",release_file=str((act/"CAVITY_GATE_RELEASE.json").relative_to(root)),main_budget_receipt="40c2a6f8023cf9c8")
        ack["latest_worker_reception_gm"]="df92a34a275d38a8"
        ack["latest_helper_reception_gm"]="ff0c3208da4fb193"
        ack["goal_readback_utc"]="2026-10-23T11:26:37Z"
    if (act/"CONTROL_20261023T110410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T11:34:10Z"
        ack["latest_control"]="CONTROL_20261023T110410Z.md"
    if (act/"CONTROL_20261023T113410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T12:04:10Z"
        ack["latest_control"]="CONTROL_20261023T113410Z.md"
        ack["latest_helper_reception_gm"]="4d6961b1be32dea0"
    checkpoints=sorted((root/"checkpoints").glob(root.name+"_*.md"))
    if checkpoints: ack["latest_checkpoint"]=str(checkpoints[-1].relative_to(root))
    prior=json.loads((packet/"MAIN_ACK.json").read_text()) if (packet/"MAIN_ACK.json").exists() else {}
    recovery=act/"AUTH_RECOVERY_20261023T1146.json"
    if recovery.exists():
        ar=json.loads(recovery.read_text())
        ack["authentication_recovery"]={"receipt":str(recovery.relative_to(root)),"state":ar["state"],"failure_classification":"six 11:41 startups plus sub74 mid-research failed authentication; not natural completions","current_account":"user-selected current local login; no rollback","research_activity_confirmed_utc":ar.get("research_activity_confirmed_utc"),"recovered_actors":ar.get("recovered_actors",[]),"failed_logs_preserved":True,"healthy_main_workers_restarted":False,"credentials_read_or_printed":False}
        ack["invalidated_startup_only_count"]="2026-10-23T11:41:19Z PID liveness did not establish authenticated research; superseded by actual tool activity receipt"
    ack["count_basis"]="actual_counts are owned live processes; authenticated research is separately evidenced by activity and recovery records, never inferred from startup PID alone"
    ack["live_roles_with_observed_research_activity"]=sum(x["process_alive"] and x.get("count_as_research",True) and x["activity"]["research_activity_observed"] for x in ws+hs)
    ack["verification_only_consumers"]=[x for x in ws if not x.get("count_as_research",True)]
    ack["goal_readback_utc"]="2026-10-23T11:55:27Z"
    ack["latest_helper_reception_gm"]="e1f5b8a76b5c93bf"
    if (act/"worker_followups_1256.json").exists():
        ack["verification"].update(sole_authorized_gate="none; R35 N58 release consumed terminal; research tasks have no gate",latest_accepted_fact_id="4137c40c3effdb9e",previous_cavity_gate="terminal accepted16b7be00bddb7233",previous_n58_gate="terminal accepted4137c40c3effdb9e")
        ack["goal_readback_utc"]="2026-10-23T12:46:55Z"
        ack["latest_helper_reception_gm"]="2cea0052fb37fde1"
        ack["next_control_utc"]="2026-10-23T13:04:10Z"
        ack["latest_control"]="catchup12:34 in progress after exact-thread auth recovery"
        ack["current_human_direction"]="replenish24-20261023T124005Z"
        ack["chosen_mix"]={"target_combined":24,"ratio":"dynamic; workers and native helpers, excluding main and single verifier"}
    if (act/"CONTROL_20261023T130410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T13:34:10Z"
        ack["latest_control"]="CONTROL_20261023T130410Z.md"
        ack["latest_helper_reception_gm"]="9a0aaa5c0f7db8ff"
    if (act/"DEEP5_GATE_RELEASE.json").exists():
        ack["verification"].update(sole_authorized_gate="closuregate R1 ENTIRE deepR5 common-family consumer after complete preflight; at most one submission",release_file=str((act/"DEEP5_GATE_RELEASE.json").relative_to(root)))
        ack["goal_readback_utc"]="2026-10-23T13:13:58Z"
        ack["latest_helper_reception_gm"]="a9c4d6e4e89693ff"
    if (act/"CONTROL_20261023T133410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T14:04:10Z"
        ack["latest_control"]="CONTROL_20261023T133410Z.md"
        ack["goal_readback_utc"]="2026-10-23T13:40:23Z"
        ack["latest_helper_reception_gm"]="4bf9ff9f3985f2c1"
        ack["latest_worker_reception_gm"]="4bf9ff9f3985f2c1"
    if (act/"DEEP5_MAIN_NATIVE_BINDING.json").exists():
        ack["verification"].update(sole_authorized_gate="none; closuregate R1 ENTIRE deepR5 release consumed terminal; no other gate released",latest_accepted_fact_id="60541c9bdc0832e4",previous_deep5_gate="terminal accepted60541c9bdc0832e4",main_deep5_receipt="c46e26982fd60c2b")
        ack["pending_slots"]=[x for x in ack["pending_slots"] if x["actor"]!="closuregate"]
    if (act/"ADJOINT4_GATE_RELEASE.json").exists():
        ack["verification"].update(sole_authorized_gate="closuregate R2 ENTIRE actual adjointR4 strong-X range and conditional profile price, after complete preflight; at most ONE submission",release_file=str((act/"ADJOINT4_GATE_RELEASE.json").relative_to(root)))
        ack["latest_helper_reception_gm"]="2f973271b33dd67b"
    if (act/"CONTROL_20261023T140410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T14:34:10Z"
        ack["latest_control"]="CONTROL_20261023T140410Z.md"
        if 23 <= wc+hc <= 27: ack["state"]="ACTIVE_APPROX24_CONFIRMED"
    if (act/"ADJOINT4_MAIN_NATIVE_BINDING.json").exists():
        ack["verification"].update(sole_authorized_gate="none; closuregate R2 ENTIRE adjointR4 consumed terminal accepted; all research tasks have no gate",latest_accepted_fact_id="a29d2dae13ff679c",previous_adjoint4_gate="terminal accepted a29d2dae13ff679c",main_adjoint4_receipt="24bf07d1c9e131a7")
    if (act/"CONTROL_20261023T143410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T15:04:10Z"
        ack["next_macro_utc"]="2026-10-23T18:34:10Z"
        ack["latest_control"]="CONTROL_20261023T143410Z.md"
        ack["goal_readback_utc"]="2026-10-23T14:35:21Z"
        ack["latest_worker_reception_gm"]="58b0e92d9ffde8d5"
        ack["latest_helper_reception_gm"]="d20b13313a9f2fc8"
        ack["macro_assessment"]="modest genuine progress toward exact CB; substantial accepted finite handoff, common-domain and strong-X range interfaces; actual affordable renewal unresolved"
        if 23 <= wc+hc <= 27: ack["state"]="ACTIVE_APPROX24_CONFIRMED"
    if (act/"DEEP8_GATE_RELEASE.json").exists():
        ack["verification"].update(sole_authorized_gate="closuregate R3 ENTIRE moving-real-row R8 normalized C1 after complete preflight; at most ONE submission",release_file=str((act/"DEEP8_GATE_RELEASE.json").relative_to(root)),latest_accepted_fact_id="a29d2dae13ff679c")
        ack["latest_helper_reception_gm"]="d581b0972b769766"
    if (act/"CONTROL_20261023T150410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T15:34:10Z"
        ack["latest_control"]="CONTROL_20261023T150410Z.md"
        ack["latest_worker_reception_gm"]="4f74c2f6e98dd37b"
        ack["latest_helper_reception_gm"]="34b59243e16afe96"
    if (act/"CONTROL_20261023T153410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T16:04:10Z"
        ack["latest_control"]="CONTROL_20261023T153410Z.md"
        ack["goal_readback_utc"]="2026-10-23T15:31:14Z"
        ack["latest_worker_reception_gm"]="183aed53db33eee8"
        ack["latest_helper_reception_gm"]="183aed53db33eee8"
    if (act/"DEEP8_MAIN_REJECTION_BINDING.json").exists():
        ack["verification"].update(sole_authorized_gate="none; closuregate R3 ENTIRE deep8 consumed terminal WRONG / 0 critical / 1 gap; no retry released",previous_deep8_gate="terminal not accepted; verification0657a0cc45682bc0",latest_accepted_fact_id="a29d2dae13ff679c",main_deep8_rejection_receipt="958af129075b098a")
        ack["pending_slots"]=[x for x in ack["pending_slots"] if x["actor"]!="closuregate"]
    if (act/"CONTROL_20261023T160410Z.md").exists():
        ack["next_control_utc"]="2026-10-23T16:34:10Z"
        ack["latest_control"]="CONTROL_20261023T160410Z.md"
        ack["goal_readback_utc"]="2026-10-23T16:06:25Z"
        ack["latest_worker_reception_gm"]="216a7cacf3479583"
        ack["latest_helper_reception_gm"]="93446ba90bb19bd4"
    if (act/"PHASE7_GATE_RELEASE.json").exists():
        ack["verification"].update(sole_authorized_gate="closuregate R4 ENTIRE phaseR7 including complete AppendixA initializer, full preflight then at most ONE submission; not accepted yet",release_file=str((act/"PHASE7_GATE_RELEASE.json").relative_to(root)),main_phase7_preflight_receipt="9b2ae72d2d352947",previous_deep8_gate="terminal WRONG0657a0cc45682bc0; separate source unchanged")
        ack["latest_worker_reception_gm"]="5a9484957827fbf5"
        ack["latest_helper_reception_gm"]="9b2ae72d2d352947"
        ack["goal_readback_utc"]="2026-10-23T16:15:34Z"
        ack["latest_actual_dispatch_specs"]=["helper_followups_1622.json","worker_followups_1622.json","helper_followups_1625.json","worker_followups_1625.json","helper_followups_1627.json","worker_followups_1627.json","worker_gate_followup_1629.json"]
    for pending in ack["pending_slots"]:
        row=next(x for x in ws+hs if x["actor"]==pending["actor"])
        if row["activity"].get("terminal_auth_failure"):pending["reason"]="authentication failure, NOT natural completion; preserve and recover same task"
        elif row.get("complete_report_exists"):pending["reason"]="completed report returned; main reception/synthesis before useful successor"
        elif row in ws:pending["reason"]="worker stopped; inspect latest timestamped natural report and terminal log before any restart or reassignment"
    if wc+hc==24: ack["last_full_capacity_observed_utc"]=ack["timestamp_utc"]
    elif prior.get("last_full_capacity_observed_utc"):ack["last_full_capacity_observed_utc"]=prior["last_full_capacity_observed_utc"]
    S.atomic_write(packet/"MAIN_ACK.json",json.dumps(ack,ensure_ascii=False,indent=2)+"\n")
    S.atomic_write(packet/"PROCESS_READBACK.json",json.dumps({"timestamp_utc":ack["timestamp_utc"],"workers":ws,"helpers":hs,"counts":ack["actual_counts"]},ensure_ascii=False,indent=2)+"\n")
    if (act/"worker_followups_1256.json").exists():
        current=root/"materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/replenish24-20261023T124005Z"
        ack["instruction_id"]="replenish24-20261023T124005Z"
        ack["guidance_receipt_gm"]="bfa0be51b4b98277"
        ack["running"]=[x for x in ws+hs if x["process_alive"] and x.get("count_as_research",True) and x["activity"].get("research_activity_observed")]
        ack["started_activity_pending"]=[x for x in ws+hs if x["process_alive"] and not x["activity"].get("research_activity_observed")]
        ack["returned"]=[x for x in ws+hs if not x["process_alive"] and not x["activity"].get("terminal_auth_failure")]
        ack["failed_or_retrying"]=[x for x in ws+hs if x["activity"].get("terminal_auth_failure")]
        ack["remaining_blocker"]="none external; completed returns are being fully synthesized before distinct same-home successor dispatch" if wc+hc<23 else None
        S.atomic_write(current/"MAIN_ACK.json",json.dumps(ack,ensure_ascii=False,indent=2)+"\n")
    S.atomic_write(roster_path,json.dumps(roster,ensure_ascii=False,indent=2)+"\n")
    return ack
if "--launch" in sys.argv:
    stamp=now()
    req=(packet/"USER_REQUEST.txt").read_text().strip()
    ip=root/"expert_guidance/INSTRUCTIONS.md";gp=root/"expert_guidance/GUIDANCE.md"
    if roster["instruction_id"] not in ip.read_text():
        with ip.open("a") as f:f.write("\n\n# "+roster["instruction_id"]+" — "+stamp+"\n\n用户原话（逐字）：\n> "+req+"\n\n本次转达（逐字）：\n> 用户再次明确增加投入：我建议再双倍投入，工人助手数量不一定要相等，自己分配。请立即完整读取 /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/parallel24-20261023T103738Z/HANDOFF.md、USER_REQUEST.txt、POLICY.json 及 OPERATOR.md 新置顶。在同一当前 Goal 把原约12名研究角色提高到约24名实际运行角色（不含main和单verifier）；工人与助手比例由你自主决定和动态调整，不要求各12。保留在途和已接受成果，围绕当前真实缺口分配不同任务，复用Rethlas历史，及时补位。沿用此前原生建目录/assign/start/sub流程。请写并更新该目录MAIN_ACK.json，列实际启动任务、进程和待启动项，然后继续研究。二维、旧Goal、模型账户及单一核验边界保持，不新开Goal，不重复启动。\n\n执行：同一Goal，初始自主8工人+16助手，实际进程为准，动态补位。原生目录/assign/start/sub，保留单gate与全部保护；无新增数学结论。GM2fae92d3788bb163。\n")
        S.atomic_write(gp,"# 当前资源命令 — "+roster["instruction_id"]+"\n\n用户原话："+req+"\n\n同一当前三维Goal立即把旧约12研究角色提高到约24实际角色；main初始选择8证明工人+16原生助手，动态调整而不要求相等。保留R32唯一gate、deepR4和健康在途助手；四份完整自然报告已接收后补派。MAIN_ACK及实际PID写parallel24材料目录。旧约6/12建议被取代；二维、旧Goal、原模型账户、单verifier和原精确目标不变。无新Goal/deadline/tokenbudget/发布。\n\n"+gp.read_text())
    snapshot()
    created=[]
    meta=json.loads((root/"project.json").read_text())
    for name in ["closurephase","closurebudget"]:
        home=root/"workers"/name
        if not home.exists():
            wl=L.WorkerLayout(home)
            wl.local_memory.mkdir(parents=True)
            wl.logs.mkdir()
            S.symlink(L.worker_md(),home/"AGENTS.md")
            (home/".agents").mkdir()
            S.symlink(L.worker_skills_dir(),home/".agents/skills")
            S.write_codex_config(wl)
            codex.provision_codex_home(wl.codex_home)
            S.atomic_write(wl.role,"MODEL=gpt-6-astra\nREASONING_EFFORT=max\nROLE=max\nPHAROS_AUTHOR="+name+"\n")
            S.atomic_write(wl.status,json.dumps({"worker":name,"state":"created","round":0},indent=2))
            created.append(name)
        if name not in meta["workers"]:meta["workers"].append(name)
    meta.setdefault("stage_worker_rosters",{})["20261023T103738Z"]=["closurephase","closurebudget"]
    S.atomic_write(root/"project.json",json.dumps(meta,ensure_ascii=False,indent=2)+"\n")
    S.atomic_write(packet/"WORKER_PROVISIONING.json",json.dumps({"created":created,"native_primitives":["WorkerLayout","scaffold.symlink","scaffold.write_codex_config","codex.provision_codex_home","scaffold.atomic_write"],"model":"gpt-6-astra","reasoning_effort":"max","verify_port_unchanged":8191,"timestamp_utc":now(),"old_worker_homes_modified":False,"new_goal":False},indent=2)+"\n")
    for w in roster["workers"]:
        if w["preserve"]:continue
        pf=root/"workers"/w["actor"]/".pid"
        if pf.exists() and readproc(int(pf.read_text())):continue
        if w.get("launched_utc"):continue
        target=root.name+"/"+w["actor"]
        r=subprocess.run(["pharos","assign",target,"--file",str(root/w["task_file"])],capture_output=True,text=True,check=True)
        assert (root/w["task_file"]).read_bytes()==(root/"workers"/w["actor"]/"TASK.md").read_bytes()
        env=os.environ.copy();env["PHAROS_MAX_ROUNDS"]=str(w["round"])
        r=subprocess.run(["pharos","start",target],capture_output=True,text=True,check=True,env=env)
        w["launch_result"]=r.stdout.strip();w["launched_utc"]=now()
        snapshot();print(w["actor"],w["launch_result"],flush=True)
    for h in roster["helpers"]:
        if h["preserve"]:continue
        pf=act/(h["stem"]+".pid")
        if pf.exists() and readproc(int(pf.read_text())):continue
        if h.get("launched_utc"):continue
        env=os.environ.copy();env["PYTHONUNBUFFERED"]="1"
        target=root.name+"/"+h["actor"] if h.get("reuse") else root.name
        with (act/(h["stem"]+".launch.log")).open("a") as log:
            p=subprocess.Popen(["pharos","sub",target,(act/(h["stem"]+".txt")).read_text()],stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,env=env,cwd=root)
        pf.write_text(str(p.pid)+"\n");h["launched_utc"]=now()
        snapshot();print(h["stem"],p.pid,flush=True)
ack=snapshot()
if "--brief" in sys.argv:
    print(json.dumps({"timestamp_utc":ack["timestamp_utc"],"actual_counts":ack["actual_counts"],"live_with_successful_tools":ack["live_roles_with_observed_research_activity"],"pending":[x["actor"] for x in ack["pending_slots"]],"startup_only":[x["actor"] for x in ack.get("started_activity_pending",[])],"auth_failed":[x["actor"] for x in ack.get("failed_or_retrying",[])]},ensure_ascii=False,indent=2))
else:
    print(json.dumps({"timestamp_utc":ack["timestamp_utc"],"actual_counts":ack["actual_counts"],"pending_slots":ack["pending_slots"]},ensure_ascii=False,indent=2))
