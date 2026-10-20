"""Publish final R013 mathematics once, with authentic bounded native evidence."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[3]
R = ROOT / "runtime"
TAG = "MATH_FINAL_003"
STAGES = ["R1_001", "R2_001", "MAIN_003", "C_003", "MAIN_004"]

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")

def third_party_call(command):
    return any(marker in command for marker in [
        "input/external", "input\\\\external", "Hovsepyan",
        "Stefanov_Uhlmann", "2507.13986",
    ])

assert not (R / (TAG + "_SELECTION.json")).exists()
assert (R / "COORDINATOR_FINAL_MATH_READ_RECEIPT.json").is_file()
assert (ROOT / "delivery/FINAL_FROZEN_AND_PROMPT_AUDIT.json").is_file()
selected = []
duplicates = []
tracked = subprocess.check_output(
    ["git", "ls-files", "-z", "--",
     ROOT.relative_to(REPO).as_posix() + "/results/frozen"],
    cwd=REPO,
).decode().split("\0")
published_by_hash = {}
for rel in tracked:
    if not rel:
        continue
    path = REPO / rel
    if path.name == "FROZEN_MANIFEST.json":
        continue
    published_by_hash.setdefault(sha(path.read_bytes()), path)

for stage in STAGES:
    origin = R / "dispatches" / stage
    completion = json.loads((origin / "COMPLETION.json").read_text())
    assert completion["exit_code"] == 0 and completion["final_exists"]
    audit = json.loads((origin / "VISIBLE_DISPATCH_AUDIT.json").read_text())
    assert audit["exact_bytes_equal"]
    dest = ROOT / "evidence/final_math" / stage
    assert not dest.exists()
    dest.mkdir(parents=True)
    for name in [
        "ACTUAL_VISIBLE_PROMPT.md", "COMPLETION.json", "DISPATCH.json",
        "FINAL.md", "PROCESS.json", "PROMPT_MANIFEST.json",
        "PUBLIC_OBSERVATION.json", "VISIBLE_DISPATCH_AUDIT.json", "stderr.log",
    ]:
        (dest / name).write_bytes((origin / name).read_bytes())

    omitted = []
    events = []
    for line in (origin / "PUBLIC_EVENTS.jsonl").read_text(
        encoding="utf-8"
    ).splitlines():
        event = json.loads(line)
        item = event.get("item", {})
        if item.get("type") == "command_execution" and third_party_call(
            item.get("command", "")
        ):
            for field in ["aggregated_output", "stdout", "stderr", "output"]:
                if field in item:
                    data = str(item[field]).encode()
                    omitted.append({
                        "source": "PUBLIC_EVENTS", "item_id": item.get("id"),
                        "field": field, "bytes": len(data), "sha256": sha(data),
                    })
                    item[field] = "[Full third-party source payload retained locally; omitted from publication.]"
        events.append(event)
    event_data = ("\n".join(json.dumps(
        event, ensure_ascii=False, separators=(",", ":")
    ) for event in events) + "\n").encode()
    (dest / "PUBLIC_EVENTS.jsonl").write_bytes(event_data)

    public_audit = json.loads(
        (origin / "PUBLIC_TOOL_CALLS_AUDIT.json").read_text(encoding="utf-8")
    )
    for call in public_audit["calls"]:
        if third_party_call(call.get("arguments", "")):
            output = public_audit["outputs"].get(call.get("call_id"))
            if output and "output" in output:
                data = output["output"].encode()
                omitted.append({
                    "source": "PUBLIC_TOOL_CALLS_AUDIT",
                    "call_id": call.get("call_id"),
                    "bytes": len(data), "sha256": sha(data),
                })
                output["output"] = "[Full third-party source payload retained locally; omitted from publication.]"
    put(dest / "PUBLIC_TOOL_CALLS_AUDIT.json", public_audit)
    put(dest / "EXPORT_SCOPE.json", {
        "at_utc": now(),
        "local_exact_public_events": str(origin / "PUBLIC_EVENTS.jsonl"),
        "original_events_sha256": sha((origin / "PUBLIC_EVENTS.jsonl").read_bytes()),
        "published_events_sha256": sha(event_data),
        "local_exact_public_tool_audit": str(origin / "PUBLIC_TOOL_CALLS_AUDIT.json"),
        "original_tool_audit_sha256": sha(
            (origin / "PUBLIC_TOOL_CALLS_AUDIT.json").read_bytes()
        ),
        "omitted_third_party_payloads": omitted,
        "hidden_reasoning_exported": False,
        "prompts_proofs_first_reports_dispatches_preserved": True,
    })
    selected.extend(path for path in dest.iterdir() if path.is_file())
    frozen = ROOT / "results/frozen" / stage
    for path in sorted(frozen.rglob("*")):
        if not path.is_file():
            continue
        digest = sha(path.read_bytes())
        previous = published_by_hash.get(digest)
        if path.name != "FROZEN_MANIFEST.json" and previous:
            duplicates.append({
                "local_freeze_path": path.relative_to(ROOT).as_posix(),
                "published_unchanged_original": previous.relative_to(ROOT).as_posix(),
                "sha256": digest,
            })
        else:
            selected.append(path)
            if path.name != "FROZEN_MANIFEST.json":
                published_by_hash.setdefault(digest, path)

put(ROOT / "delivery/FINAL_UNCHANGED_REFERENCES.json", {
    "at_utc": now(),
    "scope": "Each local frozen manifest inventories the complete role directory. "
             "Unchanged artifacts resolve to these exact previously published "
             "or earlier selected paths; they are not copied repeatedly.",
    "references": duplicates,
})
selected.append(ROOT / "delivery/FINAL_UNCHANGED_REFERENCES.json")
for name in [
    "REPORT.md", "PROOF_INVENTORY.md", "REVIEW_SCOPE.md", "DEPENDENCIES.md",
    "RESUME.md", "CONTROL_AND_DELIVERY.md",
]:
    selected.append(ROOT / name)
selected.append(ROOT / "results/COORDINATOR_ORIGINAL_COLUMN_LOOP_TEST_007.md")
selected.append(ROOT / "results/COORDINATOR_METADATA_ERRATUM_008.md")
selected.append(ROOT / "input/prompts/MAIN_004.md")
for name in [
    "COORDINATOR_FRESH_REVIEW_READ_RECEIPT.json",
    "COORDINATOR_FINAL_MATH_READ_RECEIPT.json",
    "ADJUDICATION_INPUT_DELIVERY.json", "ADJUDICATION_VISIBLE_PROMPT.json",
    "ADJUDICATION_LAUNCH.json", "FINAL_MATH_BINDING.json",
    "RUN_CLOCK.json", "ACTIVATION_BINDING.json", "ENTRY_BINDING_CHECK.json",
    "GOAL_ACTIVATION_READBACK.json", "GOAL_TOOL_ACTIVE_READBACK.json",
    "WATCHDOG_ARMED.json", "WATCHDOG_LAUNCH.json",
    "production_watchdog.py", "control_rpc.py", "run_native.py",
    "prepare_and_launch_adjudication.py", "prepare_final_math_publication.py",
    "publication.py", "write_final_reports.py", "record_final_math_reads.py",
]:
    selected.append(R / name)
for name in [
    "MATH_SECOND_WAVE_002_PUBLICATION.json",
    "MATH_SECOND_WAVE_002_REMOTE_READBACK.json",
    "MATH_SECOND_WAVE_002_ISOLATION.json",
    "FINAL_FROZEN_AND_PROMPT_AUDIT.json",
    "FINAL_DOCUMENT_LINKS_AUDIT.json",
]:
    selected.append(ROOT / "delivery" / name)
for path in selected:
    assert path.is_file(), path
put(R / (TAG + "_SELECTION.json"), {
    "at_utc": now(),
    "paths": sorted(set(path.relative_to(REPO).as_posix() for path in selected)),
    "scope": "Completed final mathematics, two fresh scoped reviews, actual "
             "participating challenge, original-main adjudication and authentic "
             "public evidence. Control stop/pause receipts follow separately.",
})
print(json.dumps({
    "tag": TAG, "selected": len(set(selected)),
    "unchanged_artifacts_referenced": len(duplicates),
}))
