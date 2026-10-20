"""Request the already-armed independent close path after fixed mathematical delivery."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "runtime"

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

assert not (R / "EARLY_CLOSE_REQUEST.json").exists()
assert json.loads((R / "DISPATCH_GATE.json").read_text())["status"] == "OPEN_R013"
assert not (R / "WATCHDOG_ERROR.json").exists()
publication = json.loads(
    (ROOT / "delivery/MATH_FINAL_003_PUBLICATION.json").read_text()
)
readback_path = ROOT / "delivery/MATH_FINAL_003_REMOTE_READBACK.json"
readback = json.loads(readback_path.read_text())
assert readback["all_equal"] and readback["commit"] == publication["commit"]
binding = json.loads((R / "FINAL_MATH_BINDING.json").read_text())
assert binding["next_decision"] == "BOUNDED_CHECKPOINT"
assert binding["whole_original_problem_proved"] is False
completed = []
for path in sorted((R / "dispatches").glob("*/DISPATCH.json")):
    stage = path.parent.name
    completion = json.loads((path.parent / "COMPLETION.json").read_text())
    assert completion["exit_code"] == 0 and completion["final_exists"], stage
    events = [
        json.loads(line) for line in
        (path.parent / "events.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert any(event.get("type") == "turn.completed" for event in events), stage
    completed.append({"stage": stage, "actual_completion": completion})
armed = json.loads((R / "WATCHDOG_ARMED.json").read_text())
query = (
    "$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "
    + str(armed["pid"])
    + "'; if($p){[pscustomobject]@{pid=$p.ProcessId;command=$p.CommandLine;"
      "created=$p.CreationDate.ToUniversalTime().ToString('o')} | ConvertTo-Json -Compress}"
)
raw = subprocess.check_output(["powershell", "-NoProfile", "-Command", query])
watchdog = json.loads(raw.decode("utf-8-sig"))
assert "production_watchdog.py" in watchdog["command"]
assert str(ROOT).lower() in watchdog["command"].lower()
request = {
    "at_utc": now(),
    "activation_id": armed["activation_id"],
    "reason": "bounded mathematical CHECKPOINT after actual different attacks, "
              "original-main synthesis, two fresh scoped reconstructions and "
              "the participating nonleading keep/drop challenge",
    "authorization_basis": "Current R013 user request and fixed TASK section 7 "
                           "permit bounded CHECKPOINT without mechanically using "
                           "the six-hour maximum; use the requested existing "
                           "Goal pause/readback and own-task stop path.",
    "fixed_math_commit": publication["commit"],
    "fixed_math_remote_readback_all_equal": True,
    "remote_receipt_sha256": hashlib.sha256(readback_path.read_bytes()).hexdigest(),
    "all_model_stages_completed_naturally": completed,
    "watchdog_live_observation": watchdog,
    "original_hard_end_utc": armed["deadline_utc"],
    "whole_original_problem_complete": False,
    "new_goal_created": False,
    "auto_next_round": False,
    "requested_action": "close dispatch; stop only owned registered tasks; "
                        "pause/read back same Goal; no more mathematical model work",
}
with (R / "EARLY_CLOSE_REQUEST.json").open("x", encoding="utf-8") as stream:
    json.dump(request, stream, ensure_ascii=False, indent=2)
    stream.write("\n")
print(json.dumps({
    "at_utc": request["at_utc"],
    "requested": "independent_checkpoint_close",
    "fixed_math_commit": publication["commit"],
    "model_stages_completed": len(completed),
    "pause_not_yet_claimed": True,
}))
