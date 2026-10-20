"""Normal closeout of this activation only, after byte-verified math publication."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, time
from hard_stop_watchdog import process_time

A = Path(__file__).resolve().parents[1]
R, P = A / "runtime", A / "publication"
O = A / "native/generation/results/c151"
now = lambda: datetime.now(timezone.utc).isoformat()
def save(path, value):
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2) + "\n", encoding="utf8")
    os.replace(temp, path)

contract = json.loads((A / "RUN_CONTRACT.json").read_bytes())
last = json.loads((P / "LAST_PUBLICATION.json").read_bytes())
assert "math_001" in last["readback_file"]
readback_path = Path(last["readback_file"])
assert readback_path.is_file()
reg = json.loads((R / "ROLE_REGISTRY.json").read_bytes())
assert reg["native_verifications_inflight"] == 0
main_return = json.loads((R / "controller/MAIN_LAST_RETURN.json").read_bytes())
assert main_return["turn"]["status"] == "completed"
author = next(role for role in reg["roles"] if role["role"] == "author")
assert author["thread_id"] == main_return["thread_id"]
command = R / "commands/010_final_stop.json"
assert not command.exists()
save(command, {"action": "stop", "reason": "C151 author completed, one native review returned, final math archived/read back; normal finite checkpoint closeout. No new turn or round."})
deadline = time.monotonic() + 45
while time.monotonic() < deadline:
    reg = json.loads((R / "ROLE_REGISTRY.json").read_bytes())
    active = [role for role in reg["roles"] if role["state"] == "active"]
    if not active and all(
        process_time(p["pid"]) != p["creation_time_100ns"]
        for role in reg["roles"] for p in role.get("owned_processes", [])
    ):
        break
    time.sleep(0.25)
reg = json.loads((R / "ROLE_REGISTRY.json").read_bytes())
role_liveness = []
for role in reg["roles"]:
    for item in role.get("owned_processes", []):
        observed = process_time(item["pid"])
        role_liveness.append({
            "role": role["role"], "pid": item["pid"],
            "expected_creation_time_100ns": item["creation_time_100ns"],
            "observed_creation_time_100ns": observed,
            "owned_identity_alive": observed == item["creation_time_100ns"],
            "action": "READ_ONLY_LIVENESS",
        })
assert reg["native_verifications_inflight"] == 0
assert not any(row["owned_identity_alive"] for row in role_liveness), "Owned native process still alive; do not claim closure"
assert all(role["state"] in ("completed", "stopped", "not_started") for role in reg["roles"])
save(R / "WATCHDOG_CLOSE.json", {
    "at": now(), "activation_id": contract["run_id"],
    "reason": "All registered native roles terminal; mathematical archive fixed and read back.",
})
save(P / "FINAL_ARCHIVE_DONE.json", {
    "at": now(), "activation_id": contract["run_id"],
    "head": last["head"], "readback_file": last["readback_file"],
    "scope": "Mathematical archive completed; separate operational receipt will follow.",
    "model_calls": 0, "automatic_deadline_archive_not_needed": True,
})
control_items = json.loads((R / "OWNED_CONTROLS_LAUNCH.json").read_bytes())["processes"]
deadline = time.monotonic() + 15
while time.monotonic() < deadline:
    if all(process_time(p["pid"]) != p["creation_time_100ns"] for p in control_items):
        break
    time.sleep(0.25)
controls = []
for item in control_items:
    observed = process_time(item["pid"])
    controls.append({
        "kind": item["kind"], "pid": item["pid"],
        "expected_creation_time_100ns": item["creation_time_100ns"],
        "observed_creation_time_100ns": observed,
        "owned_identity_alive": observed == item["creation_time_100ns"],
        "action": "NORMAL_CLOSE_FLAG_THEN_READ_ONLY_LIVENESS",
    })
assert not any(row["owned_identity_alive"] for row in controls), "Nonmodel control remains alive"
assert (R / "watchdog/CLOSED.json").exists()
assert (R / "deadline_archive/CLOSED.json").exists()
old_goal = json.loads((R / "final_readonly/OLD_GOAL_READONLY.json").read_bytes())
receipt = {
    "at": now(), "activation_id": contract["run_id"],
    "T0_utc": contract["T0_utc"], "hard_end_utc": contract["hard_end_utc"],
    "state": "TERMINAL_CHECKPOINT", "mathematical_verdict": "CHECKPOINT",
    "termination_reason": "Early mathematical checkpoint after actual primary and repaired alternative tests; no new physical-domain input was established.",
    "hard_end_reached": False, "author_turn": main_return,
    "native_verifications_inflight": 0,
    "actual_native_run": "20261020T093651Z_686660aac6e7",
    "actual_native_verdict": "correct",
    "accepted_scope": "Only frozen review001 initial period atlas and local estimates.",
    "formalization": "NONE",
    "model_process_liveness": role_liveness,
    "nonmodel_control_liveness": controls,
    "all_registered_owned_process_identities_gone": True,
    "old_goal_last_readonly": old_goal,
    "goal_mutation_requested": False,
    "math_commit": last["head"],
    "math_readback_sha256": hashlib.sha256(readback_path.read_bytes()).hexdigest(),
    "math_readback_file": last["readback_file"],
    "separate_terminal_receipt_commit": "TO_BE_CREATED_AFTER_THIS_RECORD",
    "provider_internal_requests": "UNKNOWN; actual owned native request returned",
    "other_projects_or_shared_services_stopped": False,
    "no_next_round": True,
}
save(O / "FINAL_PROCESS_STATE.json", receipt)
save(O / "FINAL_OPERATIONAL_RECEIPT.json", receipt)
contract["status"] = "TERMINAL_CHECKPOINT"
contract["terminal_at"] = receipt["at"]
contract["mathematical_verdict"] = "CHECKPOINT"
contract["native_verifications_inflight_at_close"] = 0
save(A / "RUN_CONTRACT.json", contract)
lines = []
for path in sorted(O.rglob("*")):
    if path.is_file() and path != O / "CHECKSUMS.sha256":
        lines.append(hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.relative_to(O).as_posix())
(O / "CHECKSUMS.sha256").write_text("\n".join(lines) + "\n", encoding="utf8")
print(json.dumps({
    "state": receipt["state"], "owned_processes_closed": True,
    "native_verifications_inflight": 0, "old_goal_status": old_goal["status"],
    "math_commit": last["head"], "no_next_round": True,
}))
