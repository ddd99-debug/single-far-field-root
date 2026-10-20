"""Close only creation-time-bound C153 processes after mathematical readback."""
from pathlib import Path
from datetime import datetime,timezone
import ctypes,hashlib,json,os,time
from ctypes import wintypes
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
R=A/"runtime";P=A/"publication";O=A/"native/generation/results/c153"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    t=p.with_suffix(p.suffix+".tmp")
    t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8");os.replace(t,p)
k=ctypes.WinDLL("kernel32",use_last_error=True)
k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
k.GetProcessTimes.argtypes=[wintypes.HANDLE]+[ctypes.c_void_p]*4
k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.c_void_p]
k.WaitForSingleObject.argtypes=[wintypes.HANDLE,wintypes.DWORD];k.WaitForSingleObject.restype=wintypes.DWORD
k.CloseHandle.argtypes=[wintypes.HANDLE]
def observe(item):
    h=k.OpenProcess(0x1000|0x100000,False,item["pid"])
    v={"at":now(),"pid":item["pid"],"expected_creation_time_100ns":item["creation_time_100ns"]}
    if not h:
        error=ctypes.get_last_error()
        return {**v,"open_error":error,"status":"NOT_PRESENT" if error==87 else "UNKNOWN_OPEN_ERROR"}
    try:
        t=[ctypes.c_uint64() for _ in range(4)]
        assert k.GetProcessTimes(h,*[ctypes.byref(x) for x in t])
        code=wintypes.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(code))
        wait=k.WaitForSingleObject(h,0);match=t[0].value==item["creation_time_100ns"]
        status="IDENTITY_REUSED_NOT_OWNED" if not match else ("EXITED" if wait==0 and t[1].value else "RUNNING" if wait==258 else "UNKNOWN_WAIT_STATE")
        return {**v,"observed_creation_time_100ns":t[0].value,"exit_time_100ns":t[1].value,"exit_code":code.value,"status":status}
    finally:k.CloseHandle(h)
if __name__=="__main__":
    terminal={"NOT_PRESENT","EXITED","IDENTITY_REUSED_NOT_OWNED"}
    contract=json.loads((A/"RUN_CONTRACT.json").read_bytes())
    assert contract["run_id"]=="C153_20261020T161647Z"
    last=json.loads((P/"LAST_PUBLICATION.json").read_bytes())
    assert "math_002" in last["readback_file"]
    rb=Path(last["readback_file"]);assert json.loads(rb.read_bytes())["remote_all_bytes_equal"]
    reg=json.loads((R/"ROLE_REGISTRY.json").read_bytes())
    assert reg["native_verifications_inflight"]==0
    assert all(x["state"] in ("completed","stopped","not_started") for x in reg["roles"])
    owned=[{**p,"role":r["role"]} for r in reg["roles"] for p in r["owned_processes"]]
    for name in ["AUTHOR_CONTROLLER_LAUNCH.json","AUTHOR_CONTROLLER_RESUME_001.json","AUTHOR_CONTROLLER_ROUTE_LAUNCH.json","NATIVE_REVIEW_LAUNCH_001.json"]:
        d=json.loads((R/name).read_bytes());owned.append({**d,"role":name})
    rows=[{**observe(x),"role":x["role"]} for x in owned]
    assert all(x["status"] in terminal for x in rows),rows
    for directory in ["controller","controller_resumed","controller_routed"]:
        assert (R/directory/"PROCESS_EXIT.json").exists()
    endread=R/"final_readonly_terminal"
    old=json.loads((endread/"OLD_GOAL_READONLY.json").read_bytes())
    assert old["status"]=="paused"
    assert json.loads((endread/"PROCESS_EXIT.json").read_bytes())["exit_code"]==0
    acceptance=json.loads((O/"review_001/ACCEPTANCE.json").read_bytes())
    assert acceptance["native_verdict"]=="correct"
    save(R/"WATCHDOG_CLOSE.json",{"at":now(),"activation_id":contract["run_id"],"reason":"Accepted scoped math archived and raw-readback verified; author/verifier returned and all bound research processes exited; no further model tasks."})
    save(P/"FINAL_ARCHIVE_DONE.json",{"at":now(),"activation_id":contract["run_id"],"head":last["head"],"readback_file":last["readback_file"],"model_calls":0,"scope":"Mathematical archive and readback complete. Separate operational receipt follows."})
    controls=json.loads((R/"OWNED_CONTROLS_LAUNCH.json").read_bytes())["processes"]
    end=time.monotonic()+25
    while True:
        states=[{**observe(x),"kind":x["kind"]} for x in controls]
        if all(x["status"] in terminal for x in states):break
        assert time.monotonic()<end,states
        time.sleep(.5)
    assert (R/"watchdog/CLOSED.json").exists() and (R/"deadline_archive/CLOSED.json").exists()
    receipt={"at":now(),"activation_id":contract["run_id"],"T0_utc":contract["T0_utc"],"hard_end_utc":contract["hard_end_utc"],"state":"TERMINAL_CHECKPOINT","C153_qualitative_exit":"ACHIEVED","mathematical_general_CB":"UNRESOLVED","termination_reason":"The authorized qualitative high-frequency goal completed with independent native correct; private mathematical archive and per-path raw readback completed. No additional research authorized in this activation.","hard_end_reached":False,"native_verifications_inflight":0,"native_run_id":acceptance["native_run_id"],"native_verdict":"correct","acceptance_sha256":sha((O/"review_001/ACCEPTANCE.json").read_bytes()),"accepted_scope":acceptance["accepted"],"excluded_scope":acceptance["excluded"],"formalization":"NONE","owned_native_processes":rows,"owned_nonmodel_controls":states,"all_registered_owned_processes_exited":True,"old_goal_readonly":old,"old_goal_mutated":False,"provider_internal_requests":"UNKNOWN; actual native call returned and local bound processes exited","role_scope":"maximum two registered active model contexts including root at each stage; recursive dispatch features disabled; config/memory routing deviation preserved separately","native_routing_deviation_preserved":True,"math_commit":last["head"],"math_readback_sha256":sha(rb.read_bytes()),"math_readback_file":str(rb),"separate_terminal_receipt_commit":"Will be fixed by a later additive commit; no self-hash cycle.","shared_services_or_other_projects_stopped":False,"no_next_round":True,"new_model_requests_during_closeout":0}
    assert not (O/"FINAL_OPERATIONAL_RECEIPT.json").exists()
    save(O/"FINAL_OPERATIONAL_RECEIPT.json",receipt);save(O/"FINAL_PROCESS_STATE.json",receipt)
    save(R/"FINAL_PROCESS_READBACK.json",receipt)
    save(O/"FINAL_RECEIPT_BINDING.json",{"at":now(),"files":[{"path":name,"bytes":(O/name).stat().st_size,"sha256":sha((O/name).read_bytes())} for name in ["FINAL_OPERATIONAL_RECEIPT.json","FINAL_PROCESS_STATE.json"]],"mathematical_archive_unchanged":True,"old_author_checksums_unchanged":True})
    contract.update(status="TERMINAL_CHECKPOINT",terminal_at=receipt["at"],native_verifications_inflight=0,C153_scoped_qualitative_goal="ACHIEVED",general_CB="UNRESOLVED",no_next_round=True)
    save(A/"RUN_CONTRACT.json",contract)
    (R/"producer_sources/c153_finish_controls_001.py").write_bytes(Path(__file__).read_bytes())
    print(json.dumps({"state":"TERMINAL_CHECKPOINT","old_goal":"paused","native_inflight":0,"all_bound_processes_exited":True,"math_commit":last["head"],"new_model_calls":0}))
