"""Read-only process reconciliation after the C153 watchdog close-read error."""
from pathlib import Path
import importlib.util
import json
from datetime import datetime, timezone

source = Path("G:/c153_finish_controls_001.py")
spec = importlib.util.spec_from_file_location("c153_close_helpers", source)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
A, R, P, O = m.A, m.R, m.P, m.O
load = lambda p: json.loads(p.read_bytes())
terminal = {"NOT_PRESENT", "EXITED", "IDENTITY_REUSED_NOT_OWNED"}
contract = load(A / "RUN_CONTRACT.json")
assert contract["run_id"] == "C153_20261020T161647Z"
last = load(P / "LAST_PUBLICATION.json")
assert last["head"] == "7c5dbf5918ec50e930b9e90f4786c6d560f41dd3"
rb = Path(last["readback_file"])
assert load(rb)["remote_all_bytes_equal"]
reg = load(R / "ROLE_REGISTRY.json")
assert reg["native_verifications_inflight"] == 0
assert all(r["state"] in ("completed", "stopped", "not_started") for r in reg["roles"])
owned = [{**p, "role": r["role"]} for r in reg["roles"] for p in r["owned_processes"]]
for name in ("AUTHOR_CONTROLLER_LAUNCH.json", "AUTHOR_CONTROLLER_RESUME_001.json",
             "AUTHOR_CONTROLLER_ROUTE_LAUNCH.json", "NATIVE_REVIEW_LAUNCH_001.json"):
    owned.append({**load(R / name), "role": name})
rows = [{**m.observe(x), "role": x["role"]} for x in owned]
controls = load(R / "OWNED_CONTROLS_LAUNCH.json")["processes"]
states = [{**m.observe(x), "kind": x["kind"]} for x in controls]
assert all(x["status"] in terminal for x in rows + states), rows + states

stderr = R / "watchdog_stderr.txt"
assert "PermissionError" in stderr.read_text(encoding="utf8")
assert not (R / "watchdog/CLOSED.json").exists()
assert (R / "deadline_archive/CLOSED.json").exists()
old = load(R / "final_readonly_terminal/OLD_GOAL_READONLY.json")
assert old["status"] == "paused" and old["mutation_requested"] is False
assert load(R / "final_readonly_terminal/PROCESS_EXIT.json")["exit_code"] == 0
acceptance = load(O / "review_001/ACCEPTANCE.json")
assert acceptance["native_verdict"] == "correct"

producer = R / "producer_sources"
producer.mkdir(exist_ok=True)
for original in (source, Path(__file__), stderr):
    destination = producer / original.name
    if destination.exists():
        assert destination.read_bytes() == original.read_bytes()
    else:
        destination.write_bytes(original.read_bytes())
error_record = {
    "at": m.now(), "activation_id": contract["run_id"],
    "watchdog_status": "EXITED_WITH_CLOSE_READ_ERROR",
    "observed_exception": "PermissionError [Errno 13] reading WATCHDOG_CLOSE.json",
    "root_cause": "UNKNOWN; no permission or execution-policy change attempted",
    "normal_watchdog_closed_receipt_exists": False,
    "deadline_archiver_closed": load(R / "deadline_archive/CLOSED.json"),
    "first_closeout_script": "c153_finish_controls_001.py",
    "first_closeout_error": "AssertionError at line 66: expected both CLOSED.json receipts",
    "first_closeout_script_preserved": True,
    "watchdog_stderr_bytes": stderr.stat().st_size,
    "watchdog_stderr_sha256": m.sha(stderr.read_bytes()),
    "followup": "Creation-time-bound process queries establish no registered research or control process remains active; no restart, termination or permission change.",
    "model_or_mathematical_status_changed": False,
    "owned_control_observations": states,
}
m.save(O / "final/CLOSEOUT_RECEIPT.json", error_record)
receipt = {
    "at": m.now(), "activation_id": contract["run_id"],
    "T0_utc": datetime.fromisoformat(contract["T0_utc"]).astimezone(timezone.utc).isoformat(),
    "hard_end_utc": datetime.fromisoformat(contract["hard_end_utc"]).astimezone(timezone.utc).isoformat(),
    "state": "TERMINAL_CHECKPOINT",
    "C153_qualitative_exit": "ACHIEVED",
    "mathematical_general_CB": "UNRESOLVED",
    "termination_reason": "Authorized qualitative result independently verified; mathematical archive and raw-byte readback complete. No further research.",
    "hard_end_reached": False,
    "native_verifications_inflight": 0,
    "native_run_id": acceptance["native_run_id"],
    "native_verdict": acceptance["native_verdict"],
    "acceptance_sha256": m.sha((O / "review_001/ACCEPTANCE.json").read_bytes()),
    "accepted_scope": acceptance["accepted"], "excluded_scope": acceptance["excluded"],
    "formalization": "NONE",
    "owned_native_processes": rows,
    "owned_nonmodel_controls": states,
    "all_registered_owned_processes_exited": True,
    "control_closeout_error": error_record,
    "old_goal_readonly": old, "old_goal_mutated": False,
    "provider_internal_requests": "UNKNOWN; native call returned and local bound processes exited",
    "native_routing_deviation_preserved": True,
    "math_commit": last["head"],
    "math_readback_file": str(rb), "math_readback_sha256": m.sha(rb.read_bytes()),
    "separate_terminal_receipt_commit": "A later additive commit will fix this receipt.",
    "other_projects_or_shared_services_stopped": False,
    "no_next_round": True, "new_model_requests_during_closeout": 0,
}
for target in (O / "FINAL_OPERATIONAL_RECEIPT.json", O / "FINAL_PROCESS_STATE.json"):
    assert not target.exists()
    m.save(target, receipt)
m.save(R / "FINAL_PROCESS_READBACK.json", receipt)
contract.update(status="TERMINAL_CHECKPOINT", terminal_at=receipt["at"],
                native_verifications_inflight=0, C153_scoped_qualitative_goal="ACHIEVED",
                general_CB="UNRESOLVED", no_next_round=True,
                nonmodel_closeout="all owned processes exited; watchdog close-read error preserved")
m.save(A / "RUN_CONTRACT.json", contract)
print(json.dumps({"state": receipt["state"], "observed_at": receipt["at"],
                  "owned_process_states": rows + states,
                  "old_goal_last_read": old, "native_inflight": 0,
                  "watchdog_close_error_preserved": True}, ensure_ascii=False))
