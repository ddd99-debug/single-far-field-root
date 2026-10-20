"""Complete the same closeout using process exit state, not object existence."""
from pathlib import Path
from datetime import datetime, timezone
import ctypes, hashlib, json, os, time
from ctypes import wintypes

A = Path(__file__).resolve().parents[1]
R, P = A / "runtime", A / "publication"
O = A / "native/generation/results/c152"
now = lambda: datetime.now(timezone.utc).isoformat()
def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2) + "\n", encoding="utf8")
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
        exit_code = wintypes.DWORD()
        assert k.GetExitCodeProcess(h, ctypes.byref(exit_code))
        wait = k.WaitForSingleObject(h, 0)
        match = times[0].value == item["creation_time_100ns"]
        status = "IDENTITY_REUSED_NOT_OWNED" if not match else (
            "EXITED" if wait == 0 and times[1].value != 0 else
            "RUNNING" if wait == 258 else "UNKNOWN_WAIT_STATE")
        return {**result, "observed_creation_time_100ns": times[0].value,
                "exit_time_100ns": times[1].value, "exit_code": exit_code.value,
                "wait_status": wait, "status": status}
    finally:
        k.CloseHandle(h)

closed = {"NOT_PRESENT", "EXITED", "IDENTITY_REUSED_NOT_OWNED"}
contract = json.loads((A / "RUN_CONTRACT.json").read_bytes())
last = json.loads((P / "LAST_PUBLICATION.json").read_bytes())
assert "math_001" in last["readback_file"]
reg = json.loads((R / "ROLE_REGISTRY.json").read_bytes())
assert reg["native_verifications_inflight"] == 0
assert all(role["state"] in ("completed", "stopped", "not_started") for role in reg["roles"])
main_return = json.loads((R / "controller/MAIN_LAST_RETURN.json").read_bytes())
assert main_return["turn"]["status"] == "completed"
assert (R / "controller/STOP_EVIDENCE.json").exists()
roles = [{**observe(item), "role": role["role"]}
         for role in reg["roles"] for item in role.get("owned_processes", [])]
assert all(row["status"] in closed for row in roles), roles
failure_dir = O / "closeout_failure_001"
save(failure_dir / "FINAL_PROCESS_STATE.json", {
    "at": now(), "failure_type": "EXITED_PROCESS_OBJECT_MISCLASSIFIED_AS_RUNNING",
    "original_script": "runtime/finish_c152_controls_001.py",
    "original_sha256": hashlib.sha256((R / "finish_c152_controls_001.py").read_bytes()).hexdigest(),
    "original_error": "AssertionError: Owned native process still alive; do not claim closure",
    "actual_exit_observations": roles, "new_model_calls": 0,
    "mathematical_verdict_affected": False,
})
save(R / "WATCHDOG_CLOSE.json", {
    "at": now(), "activation_id": contract["run_id"],
    "reason": "All owned native processes exited; mathematical archive fixed and read back.",
})
save(P / "FINAL_ARCHIVE_DONE.json", {
    "at": now(), "activation_id": contract["run_id"], "head": last["head"],
    "readback_file": last["readback_file"], "model_calls": 0,
    "scope": "Math archive complete; separate operational receipt follows.",
})
items = json.loads((R / "OWNED_CONTROLS_LAUNCH.json").read_bytes())["processes"]
end = time.monotonic() + 20
while True:
    controls = [{**observe(item), "kind": item["kind"]} for item in items]
    if all(row["status"] in closed for row in controls):
        break
    assert time.monotonic() < end, controls
    time.sleep(0.5)
assert (R / "watchdog/CLOSED.json").exists()
assert (R / "deadline_archive/CLOSED.json").exists()
old_goal = json.loads((R / "final_readonly/OLD_GOAL_READONLY.json").read_bytes())
readback = Path(last["readback_file"])
receipt = {
    "at": now(), "activation_id": contract["run_id"],
    "T0_utc": contract["T0_utc"], "hard_end_utc": contract["hard_end_utc"],
    "state": "TERMINAL_CHECKPOINT", "mathematical_verdict": "CHECKPOINT",
    "termination_reason": "Early mathematical checkpoint after primary and repaired alternative tests; no new physical-domain certificate.",
    "hard_end_reached": False, "author_turn": main_return,
    "native_verifications_inflight": 0,
    "actual_native_run": "20261020T093651Z_686660aac6e7",
    "actual_native_verdict": "correct",
    "accepted_scope": "Only frozen review001 initial period atlas and local estimates.",
    "formalization": "NONE", "owned_native_processes": roles,
    "owned_nonmodel_controls": controls,
    "all_registered_owned_processes_exited": True,
    "old_goal_last_readonly": old_goal, "goal_mutation_requested": False,
    "math_commit": last["head"],
    "math_readback_sha256": hashlib.sha256(readback.read_bytes()).hexdigest(),
    "math_readback_file": last["readback_file"],
    "separate_terminal_receipt_commit": "Created after this record, avoiding self-hash cycle.",
    "provider_internal_requests": "UNKNOWN; actual owned native request returned",
    "other_projects_or_shared_services_stopped": False,
    "no_next_round": True, "new_model_calls_during_closeout": 0,
}
save(O / "FINAL_PROCESS_STATE.json", receipt)
save(O / "FINAL_OPERATIONAL_RECEIPT.json", receipt)
contract.update(status="TERMINAL_CHECKPOINT", terminal_at=receipt["at"],
                mathematical_verdict="CHECKPOINT", native_verifications_inflight_at_close=0)
save(A / "RUN_CONTRACT.json", contract)
lines = []
for path in sorted(O.rglob("*")):
    if path.is_file() and path != O / "CHECKSUMS.sha256":
        lines.append(hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.relative_to(O).as_posix())
(O / "CHECKSUMS.sha256").write_text("\n".join(lines) + "\n", encoding="utf8")
print(json.dumps({"state": receipt["state"], "owned_processes_exited": True,
                  "native_verifications_inflight": 0, "old_goal_status": old_goal["status"],
                  "math_commit": last["head"], "no_next_round": True}))
