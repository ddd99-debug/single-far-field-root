"""Export only owned role metadata, public dispatch inputs and public finals.

No reasoning, developer/system instructions, credentials, or full transcript
are exported. Original native files and original acceptance bytes are untouched.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os

A = Path(__file__).resolve().parents[1]
P = A / "native/generation/results/c152/review_001"
D = P / "EXECUTION_ROLE_AUDIT"
D.mkdir(exist_ok=False)
source_root = Path("C:/Users/dell/.codex/sessions/2026/10/20")
parent_id = "01a159db-0cc0-7183-8c7d-9e6af9691613"
author_id = "01a159bb-8cfa-72d2-8019-9f4eabb274e3"
sha = lambda b: hashlib.sha256(b).hexdigest()
now = datetime.now(timezone.utc).isoformat()
rows = []
dispatch = []

for path in source_root.glob("*.jsonl"):
    with path.open(encoding="utf-8") as f:
        first = json.loads(next(f))
    if first.get("type") != "session_meta":
        continue
    m = first.get("payload", {})
    src = m.get("source")
    spawn = src.get("subagent", {}).get("thread_spawn", {}) if isinstance(src, dict) else {}
    if m.get("id") not in (parent_id, author_id) and spawn.get("parent_thread_id") not in (parent_id, author_id):
        continue
    safe_meta = {k: m.get(k) for k in ("id", "timestamp", "cwd", "originator", "source", "model_provider", "agent_role", "agent_nickname", "cli_version")}
    events = []
    public_finals = []
    child_calls = []
    for line in path.open(encoding="utf-8"):
        obj = json.loads(line)
        payload = obj.get("payload", {})
        typ = obj.get("type")
        if typ == "turn_context":
            events.append({"at": obj.get("timestamp"), "event": typ, "model": payload.get("model"), "effort": payload.get("effort")})
        elif typ == "event_msg" and payload.get("type") in ("task_started", "task_complete", "turn_aborted"):
            events.append({"at": obj.get("timestamp"), "event": payload.get("type"), "turn_id": payload.get("turn_id")})
        elif typ == "event_msg" and payload.get("type") == "agent_message":
            # User-visible mathematical messages only; never reasoning items.
            if m.get("id") != author_id:
                public_finals.append({"at": obj.get("timestamp"), "message": payload.get("message"), "phase": payload.get("phase")})
        elif typ == "response_item" and payload.get("type") == "function_call":
            name = payload.get("name", "")
            if name in ("spawn_agent", "send_message", "followup_task", "close_agent", "wait_agent"):
                args = json.loads(payload.get("arguments", "{}"))
                item = {"at": obj.get("timestamp"), "parent_id": m.get("id"), "tool": name,
                        "call_id": payload.get("call_id"), "arguments": args}
                dispatch.append(item)
                child_calls.append({"at": item["at"], "tool": name, "call_id": item["call_id"]})
    rows.append({"metadata": safe_meta, "events": events, "child_call_metadata": child_calls,
                 "source_basename": path.name, "source_sha256": sha(path.read_bytes()),
                 "source_transcript_exported": False})
    if public_finals:
        (D / (m["id"] + "_PUBLIC_MESSAGES.json")).write_text(json.dumps(public_finals, ensure_ascii=False, indent=2), encoding="utf-8")

children = [r for r in rows if isinstance(r["metadata"]["source"], dict)]
assert len([r for r in children if r["metadata"]["source"]["subagent"]["thread_spawn"]["parent_thread_id"] == parent_id]) == 3
(D / "ROLE_METADATA.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
(D / "ACTUAL_SUPPLEMENTAL_DISPATCH.json").write_text(json.dumps(dispatch, ensure_ascii=False, indent=2), encoding="utf-8")
audit = {
    "at": now,
    "status": "ROLE_CAP_EXCEEDED",
    "configured_limit": 3,
    "observed_active_role_peak_at_least": 6,
    "count_basis": "coordinator + ongoing native author + native verifier parent + three concurrent native verifier child contexts",
    "overlap_witness_utc": ["2026-10-20T15:09:10.752Z", "2026-10-20T15:10:24.194Z"],
    "native_request_peak": "UNKNOWN; role count is not backend request count",
    "parent_verifier": parent_id,
    "child_threads": [r["metadata"]["id"] for r in children],
    "latest_child_completion_utc": "2026-10-20T15:13:34.096Z",
    "parent_completion_utc": "2026-10-20T15:16:15.307Z",
    "native_correct_return_preserved": True,
    "mathematical_acceptance_and_execution_compliance_are_distinct": True,
    "cause": "Coordinator reserved only one verifier slot but did not explicitly constrain native verifier internal delegation in the consumed request.",
    "correction": "Record all discovered owned children and their actual completion metadata. No additional verification dispatch this activation. Never describe the prior top-level registry as proof of a three-role peak.",
    "protected_objects_modified": False,
    "shared_configuration_modified": False,
    "private_reasoning_or_full_transcripts_exported": False,
}
(D / "ROLE_CAP_DEVIATION.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
reg_path = A / "runtime/ROLE_REGISTRY.json"
reg = json.loads(reg_path.read_bytes())
existing = {r.get("thread_id") for r in reg["roles"]}
for row in children:
    m = row["metadata"]
    if m["id"] not in existing:
        reg["roles"].append({
            "role": "native_verifier_supplemental_" + (m.get("agent_nickname") or m["id"]),
            "thread_id": m["id"], "parent_thread_id": parent_id,
            "state": "completed_observed_after_discovery",
            "last_event": row["events"][-1],
            "owned_processes": [],
            "containment": "native verifier owned process tree; task completion observed separately",
        })
reg["role_cap_deviation"] = audit
tmp = reg_path.with_suffix(".json.tmp")
tmp.write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")
os.replace(tmp, reg_path)
print(json.dumps({"status": audit["status"], "role_peak_at_least": 6, "children_observed": len(children), "private_transcript_exported": False}))
