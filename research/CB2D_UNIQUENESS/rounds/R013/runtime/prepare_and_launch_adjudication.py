"""Deliver completed reviews, challenge, and a scoped author diagnostic to original main."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "runtime"
PY = r"C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe"
STAGE = "MAIN_004"

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")

assert not (R / "ADJUDICATION_LAUNCH.json").exists()
assert json.loads((R / "DISPATCH_GATE.json").read_text())["status"] == "OPEN_R013"
deliveries = []
for stage in ["R1_001", "R2_001", "C_003", "MAIN_003"]:
    completion = json.loads((R / "dispatches" / stage / "COMPLETION.json").read_text())
    assert completion["exit_code"] == 0 and completion["final_exists"]
    events = [
        json.loads(line)
        for line in (R / "dispatches" / stage / "events.jsonl").read_text(
            encoding="utf-8"
        ).splitlines() if line.strip()
    ]
    assert any(event.get("type") == "turn.completed" for event in events)
    source = ROOT / "results/frozen" / stage
    assert (source / "FROZEN_MANIFEST.json").is_file()
    if stage == "MAIN_003":
        continue
    dest = ROOT / "native/generation/input/inbox" / stage
    assert not dest.exists()
    shutil.copytree(source, dest)
    deliveries.append({
        "stage": stage,
        "source": source.relative_to(ROOT).as_posix(),
        "destination": str(dest),
        "frozen_manifest_sha256": hashlib.sha256(
            (source / "FROZEN_MANIFEST.json").read_bytes()
        ).hexdigest(),
        "reading_status": "DELIVERED_NOT_INHERITED_AS_READ",
    })
name = "COORDINATOR_ORIGINAL_COLUMN_LOOP_TEST_007.md"
source = ROOT / "results" / name
dest = ROOT / "native/generation/input/coordinator" / name
assert not dest.exists()
shutil.copyfile(source, dest)
deliveries.append({
    "source": source.relative_to(ROOT).as_posix(),
    "destination": str(dest),
    "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "status": "NEW_AUTHOR_DIAGNOSTIC_NOT_FRESH_REVIEWED",
})
put(R / "ADJUDICATION_INPUT_DELIVERY.json", {
    "at_utc": now(),
    "deliveries": deliveries,
    "fresh_reviews_completed_and_frozen_before_exchange": True,
})
prompt = (ROOT / "input/prompts" / (STAGE + ".md")).read_bytes()
put(R / "ADJUDICATION_VISIBLE_PROMPT.json", {
    "saved_before_dispatch_at_utc": now(),
    "stage": STAGE,
    "sha256": hashlib.sha256(prompt).hexdigest(),
    "bytes": len(prompt),
})
argv = [PY, "-X", "utf8", str(R / "run_native.py"), "main", STAGE]
with (R / (STAGE + ".runner.stdout.log")).open("xb") as stdout, \
     (R / (STAGE + ".runner.stderr.log")).open("xb") as stderr:
    proc = subprocess.Popen(
        argv, cwd=ROOT, stdout=stdout, stderr=stderr,
        creationflags=subprocess.CREATE_NO_WINDOW,
    )
put(R / "ADJUDICATION_LAUNCH.json", {
    "at_utc": now(),
    "stage": STAGE,
    "role": "same_original_main",
    "launcher_pid": proc.pid,
    "argv": argv,
    "mathematical_adjudication_only_no_control_delegation": True,
})
print(json.dumps({"stage": STAGE, "launcher_pid": proc.pid}))
