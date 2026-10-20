"""Close only bound C155 controls, after immutable math publication/readback."""
from pathlib import Path
from datetime import datetime, timezone
import ctypes
from ctypes import wintypes
import hashlib
import json
import os
import time

A = Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T201109Z")
R = A / "runtime"
P = A / "publication"
O = A / "native/generation/results/c155"
now = lambda: datetime.now(timezone.utc).isoformat()
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())

def save(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_suffix(p.suffix + ".tmp")
    t.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                 encoding="utf8", newline="\n")
    os.replace(t, p)

k = ctypes.WinDLL("kernel32", use_last_error=True)
k.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
k.OpenProcess.restype = wintypes.HANDLE
k.GetProcessTimes.argtypes = [wintypes.HANDLE] + [ctypes.c_void_p] * 4
k.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.c_void_p]
k.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
k.WaitForSingleObject.restype = wintypes.DWORD
k.CloseHandle.argtypes = [wintypes.HANDLE]

def observe(item):
    h = k.OpenProcess(0x1000 | 0x100000, False, item["pid"])
    v = {"at": now(), "pid": item["pid"],
         "expected_creation_time_100ns": item["creation_time_100ns"]}
    if not h:
        err = ctypes.get_last_error()
        return {**v, "open_error": err,
                "status": "NOT_PRESENT" if err == 87 else "UNKNOWN_OPEN_ERROR"}
    try:
        times = [ctypes.c_uint64() for _ in range(4)]
        assert k.GetProcessTimes(h, *[ctypes.byref(t) for t in times])
        code = wintypes.DWORD()
        assert k.GetExitCodeProcess(h, ctypes.byref(code))
        wait = k.WaitForSingleObject(h, 0)
        match = times[0].value == item["creation_time_100ns"]
        status = "IDENTITY_REUSED_NOT_OWNED" if not match else (
            "EXITED" if wait == 0 and times[1].value else
            "RUNNING" if wait == 258 else "UNKNOWN_WAIT_STATE")
        return {**v, "observed_creation_time_100ns": times[0].value,
                "exit_time_100ns": times[1].value,
                "exit_code": code.value, "status": status}
    finally:
        k.CloseHandle(h)

def main():
    terminal = {"NOT_PRESENT", "EXITED", "IDENTITY_REUSED_NOT_OWNED"}
    contract = load(A / "RUN_CONTRACT.json")
    assert contract["run_id"] == "C155_20261020T201109Z"
    assert not (O / "FINAL_OPERATIONAL_RECEIPT.json").exists()
    last = load(P / "LAST_PUBLICATION.json")
    assert "math_003" in last["readback_file"]
    rb = Path(last["readback_file"])
    assert load(rb)["remote_all_bytes_equal"]
    registry = load(R / "ROLE_REGISTRY.json")
    assert registry["native_verifications_inflight"] == 0
    assert all(r["state"] in ("completed", "stopped", "not_started")
               for r in registry["roles"])
    owned = [{**p, "role": r["role"]} for r in registry["roles"]
             for p in r["owned_processes"]]
    for name in ("NATIVE_REVIEW_LAUNCH_001.json", "NATIVE_REVIEW_LAUNCH_002.json"):
        if not (R / name).exists():
            continue
        value = load(R / name)
        owned.append({**value, "role": name})
    rows = [{**observe(p), "role": p["role"]} for p in owned]
    assert all(p["status"] in terminal for p in rows), rows
    assert (R / "controller/STOP_EVIDENCE.json").exists()

    read = R / "final_readonly"
    old_goal = load(read / "OLD_GOAL_READONLY.json")
    assert old_goal["status"] == "paused" and not old_goal["mutation_requested"]
    assert load(read / "PROCESS_EXIT.json")["exit_code"] == 0
    readonly_row = observe(load(read / "PROCESS_START.json"))
    assert readonly_row["status"] in terminal
    acceptance = load(O / "review_002/ACCEPTANCE.json")
    assert acceptance["verdict"] == "correct"

    save(R / "WATCHDOG_CLOSE.json", {
        "at": now(), "activation_id": contract["run_id"],
        "reason": "Scoped math independently verified and immutable archive read back; all owned model processes terminal. No further dispatch.",
    })
    save(P / "FINAL_ARCHIVE_DONE.json", {
        "at": now(), "activation_id": contract["run_id"],
        "head": last["head"], "readback_file": last["readback_file"],
        "model_calls": 0,
        "scope": "Mathematical archive and raw readback complete; separate operational receipt follows.",
    })
    controls = load(R / "OWNED_CONTROLS_LAUNCH.json")["processes"]
    deadline = time.monotonic() + 30
    while True:
        states = [{**observe(p), "kind": p["kind"]} for p in controls]
        if all(p["status"] in terminal for p in states):
            break
        assert time.monotonic() < deadline, states
        time.sleep(.5)
    assert (R / "watchdog/CLOSED.json").exists()
    assert (R / "deadline_archive/CLOSED.json").exists()

    receipt = {
        "at": now(), "activation_id": contract["run_id"],
        "T0_utc": contract["T0_utc"], "hard_end_utc": contract["hard_end_utc"],
        "state": "TERMINAL_CHECKPOINT", "global_W_DC": "UNPROVED",
        "all_homothetic_frequencies": "UNRESOLVED", "general_CB": "UNRESOLVED",
        "termination_reason": "New all-order actual-source bound and proper physical exclusion independently verified; full remaining two-wall correlated exponent is unpaid. Full target CHECKPOINT with limited success; no further dispatch.",
        "hard_end_reached": False, "native_verifications_inflight": 0,
        "native_run_id": acceptance["native_run_id"], "native_verdict": "correct",
        "accepted_scope": acceptance["accepted_if_correct"],
        "not_accepted": acceptance["not_accepted"],
        "acceptance_sha256": sha((O / "review_002/ACCEPTANCE.json").read_bytes()),
        "formalization": "NONE",
        "owned_native_processes": rows,
        "owned_nonmodel_controls": states,
        "readonly_client": readonly_row,
        "all_registered_owned_processes_exited": True,
        "watchdog_closed_receipt": load(R / "watchdog/CLOSED.json"),
        "deadline_archiver_closed_receipt": load(R / "deadline_archive/CLOSED.json"),
        "old_goal_readonly": old_goal, "old_goal_mutated": False,
        "provider_internal_requests": "UNKNOWN; actual native call returned and all local bound processes exited",
        "math_commit": last["head"], "math_readback_file": str(rb),
        "math_readback_sha256": sha(rb.read_bytes()),
        "separate_terminal_receipt_commit": "Will be fixed by the next append-only commit; no self-hash cycle.",
        "shared_services_or_other_projects_stopped": False,
        "no_next_round": True, "new_model_requests_during_closeout": 0,
    }
    save(O / "FINAL_OPERATIONAL_RECEIPT.json", receipt)
    save(O / "FINAL_PROCESS_STATE.json", receipt)
    save(R / "FINAL_PROCESS_READBACK.json", receipt)
    save(R / "NONMODEL_CONTROL_FINAL_READBACK.json", {
        "at": now(), "activation_id": contract["run_id"],
        "states": states, "all_owned_controls_terminal": True,
    })
    save(O / "FINAL_RECEIPT_BINDING.json", {
        "at": now(), "files": [
            {"path": p.name, "bytes": p.stat().st_size,
             "sha256": sha(p.read_bytes())}
            for p in (O / "FINAL_OPERATIONAL_RECEIPT.json",
                      O / "FINAL_PROCESS_STATE.json")],
        "mathematical_archive_unchanged": True,
    })
    contract.update(status="TERMINAL_CHECKPOINT", terminal_at=receipt["at"],
                    native_verifications_inflight=0, general_CB="UNRESOLVED",
                    no_next_round=True)
    save(A / "RUN_CONTRACT.json", contract)
    print(json.dumps({"state": receipt["state"], "observed_at": receipt["at"],
                      "old_goal": "paused", "native_inflight": 0,
                      "all_owned_processes_terminal": True,
                      "math_commit": last["head"]}))

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        save(R / "CLOSEOUT_LOCAL_FAILURE.json", {
            "at": now(), "error_type": type(exc).__name__, "error": str(exc),
            "no_claim_of_success": True, "model_calls": 0,
        })
        raise
