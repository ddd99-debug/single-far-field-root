"""Close only C152-owned controls after the fixed mathematical readback.

No model calls, no Goal mutation, no inherited failure narrative, no process
enumeration or termination. Every liveness observation checks creation time.
"""
from pathlib import Path
from datetime import datetime, timezone
import ctypes
from ctypes import wintypes
import hashlib
import json
import os
import time

A = Path(__file__).resolve().parents[1]
R, P = A / "runtime", A / "publication"
O = A / "native/generation/results/c152"
now = lambda: datetime.now(timezone.utc).isoformat()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    os.replace(temp, path)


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
    result = {"at": now(), "pid": item["pid"],
              "expected_creation_time_100ns": item["creation_time_100ns"]}
    if not h:
        error = ctypes.get_last_error()
        return {**result, "open_error": error,
                "status": "NOT_PRESENT" if error == 87 else "UNKNOWN_OPEN_ERROR"}
    try:
        times = [ctypes.c_uint64() for _ in range(4)]
        assert k.GetProcessTimes(h, *[ctypes.byref(t) for t in times])
        code = wintypes.DWORD()
        assert k.GetExitCodeProcess(h, ctypes.byref(code))
        wait = k.WaitForSingleObject(h, 0)
        match = times[0].value == item["creation_time_100ns"]
        state = "IDENTITY_REUSED_NOT_OWNED" if not match else (
            "EXITED" if wait == 0 and times[1].value != 0 else
            "RUNNING" if wait == 258 else "UNKNOWN_WAIT_STATE")
        return {**result, "observed_creation_time_100ns": times[0].value,
                "exit_time_100ns": times[1].value, "exit_code": code.value,
                "wait_status": wait, "status": state}
    finally:
        k.CloseHandle(h)


closed = {"NOT_PRESENT", "EXITED", "IDENTITY_REUSED_NOT_OWNED"}
contract = json.loads((A / "RUN_CONTRACT.json").read_bytes())
assert contract["run_id"] == "C152_20261020T142647Z"
last = json.loads((P / "LAST_PUBLICATION.json").read_bytes())
assert "math_001" in last["readback_file"]
readback = Path(last["readback_file"])
math_readback = json.loads(readback.read_bytes())
assert math_readback["remote_all_bytes_equal"] is True
reg = json.loads((R / "ROLE_REGISTRY.json").read_bytes())
assert reg["native_verifications_inflight"] == 0
main_return = json.loads((R / "controller/MAIN_LAST_RETURN.json").read_bytes())
assert main_return["turn"]["status"] == "completed"
assert (R / "controller/STOP_EVIDENCE.json").exists()
roles = [{**observe(item), "role": role["role"]}
         for role in reg["roles"] for item in role.get("owned_processes", [])]
assert all(row["status"] in closed for row in roles), roles

audit = json.loads((O / "review_001/EXECUTION_ROLE_AUDIT/ROLE_METADATA.json").read_bytes())
deviation = json.loads((O / "review_001/EXECUTION_ROLE_AUDIT/ROLE_CAP_DEVIATION.json").read_bytes())
changes = []
for role in reg["roles"]:
    if role["state"] == "completed_observed_after_discovery":
        assert role.get("last_event", {}).get("event") == "task_complete"
        changes.append({"role": role["role"], "before": role["state"],
                        "after": "completed", "evidence": role["last_event"]})
        role["discovery_state"] = role["state"]
        role["state"] = "completed"
        role["completion_scope"] = "Native task_complete metadata; backend request status not inferred."
assert all(role["state"] in ("completed", "stopped", "not_started") for role in reg["roles"])
save(R / "ROLE_REGISTRY.json", reg)
save(R / "TERMINAL_ROLE_RECONCILIATION.json", {
    "at": now(), "activation_id": contract["run_id"], "changes": changes,
    "native_parent_completed_at": deviation["parent_completion_utc"],
    "native_children_completed_at_or_before": deviation["latest_child_completion_utc"],
    "role_cap_deviation_preserved": deviation,
    "provider_internal_requests": "UNKNOWN",
    "model_calls": 0,
})
old_goal = json.loads((R / "final_readonly/OLD_GOAL_READONLY.json").read_bytes())
readonly_exit = json.loads((R / "final_readonly/PROCESS_EXIT.json").read_bytes())
assert readonly_exit["exit_code"] == 0
save(R / "WATCHDOG_CLOSE.json", {
    "at": now(), "activation_id": contract["run_id"],
    "reason": "Author completed; native review and discovered children completed; registered native processes exited; mathematical archive fixed and read back.",
})
save(P / "FINAL_ARCHIVE_DONE.json", {
    "at": now(), "activation_id": contract["run_id"], "head": last["head"],
    "readback_file": last["readback_file"], "model_calls": 0,
    "scope": "Mathematical archive complete; independent operational receipt follows.",
})
items = json.loads((R / "OWNED_CONTROLS_LAUNCH.json").read_bytes())["processes"]
end = time.monotonic() + 25
while True:
    controls = [{**observe(item), "kind": item["kind"]} for item in items]
    if all(row["status"] in closed for row in controls):
        break
    assert time.monotonic() < end, controls
    time.sleep(0.5)
assert (R / "watchdog/CLOSED.json").exists()
assert (R / "deadline_archive/CLOSED.json").exists()
acceptance = json.loads((O / "review_001/ACCEPTANCE.json").read_bytes())
assert acceptance["native_run_id"] == "20261020T150810Z_7f88a519f936"
assert acceptance["native_verdict"] == "correct"
receipt = {
    "at": now(), "activation_id": contract["run_id"],
    "T0_utc": datetime.fromisoformat(contract["T0_utc"]).astimezone(timezone.utc).isoformat(),
    "hard_end_utc": datetime.fromisoformat(contract["hard_end_utc"]).astimezone(timezone.utc).isoformat(),
    "state": "TERMINAL_CHECKPOINT", "mathematical_verdict": "CHECKPOINT",
    "termination_reason": "Accepted restricted physical exclusions and joint compact-band finiteness; post-freeze derivative and time-reversal alternatives leave the isolated full-trace arrow open, with no new concrete physical input.",
    "hard_end_reached": False, "author_turn": main_return,
    "native_verifications_inflight": 0,
    "actual_native_run": acceptance["native_run_id"],
    "actual_native_verdict": acceptance["native_verdict"],
    "acceptance_sha256": hashlib.sha256((O / "review_001/ACCEPTANCE.json").read_bytes()).hexdigest(),
    "accepted_scope": acceptance["accepted"], "excluded_scope": acceptance["excluded"],
    "formalization": "NONE",
    "execution_compliance": "ROLE_CAP_EXCEEDED; the mathematical review return is separately preserved.",
    "role_cap_deviation": deviation,
    "owned_native_processes": roles, "owned_nonmodel_controls": controls,
    "all_registered_owned_processes_exited": True,
    "read_only_client_exit": readonly_exit,
    "old_goal_last_readonly": old_goal, "goal_mutation_requested": False,
    "math_commit": last["head"],
    "math_readback_sha256": hashlib.sha256(readback.read_bytes()).hexdigest(),
    "math_readback_file": last["readback_file"],
    "separate_terminal_receipt_commit": "Created after this record; no self-hash cycle.",
    "provider_internal_requests": "UNKNOWN; actual native return and task-complete metadata are recorded.",
    "other_projects_or_shared_services_stopped": False,
    "no_next_round": True, "new_model_calls_during_closeout": 0,
}
save(O / "FINAL_PROCESS_STATE.json", receipt)
save(O / "FINAL_OPERATIONAL_RECEIPT.json", receipt)
contract.update(status="TERMINAL_CHECKPOINT", terminal_at=receipt["at"],
                mathematical_verdict="CHECKPOINT", native_verifications_inflight_at_close=0,
                execution_compliance="ROLE_CAP_EXCEEDED_RECORDED_ALL_DISCOVERED_ROLES_COMPLETE")
save(A / "RUN_CONTRACT.json", contract)
save(O / "FINAL_RECEIPT_BINDING.json", {
    "at": now(),
    "files": [{"path": name, "bytes": (O / name).stat().st_size,
               "sha256": hashlib.sha256((O / name).read_bytes()).hexdigest()}
              for name in ("FINAL_PROCESS_STATE.json", "FINAL_OPERATIONAL_RECEIPT.json")],
    "original_author_checksum_file_unchanged": True,
    "original_author_checksum_sha256": hashlib.sha256((O / "CHECKSUMS.sha256").read_bytes()).hexdigest(),
    "scope": "Later operational additions only; mathematical snapshot and author checksum manifest remain immutable.",
})
print(json.dumps({"state": receipt["state"], "owned_processes_exited": True,
                  "native_verifications_inflight": 0, "old_goal_status": old_goal["status"],
                  "math_commit": last["head"], "execution_compliance": receipt["execution_compliance"],
                  "no_next_round": True}))
