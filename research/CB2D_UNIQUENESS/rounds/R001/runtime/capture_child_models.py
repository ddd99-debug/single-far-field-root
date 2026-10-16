"""Collect metadata only for child sessions of this round's unique native main."""
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / "native/generation"
binding = json.loads((R / "PROJECT_BINDING.json").read_text(encoding="utf-8"))
parent_id = binding["RUN_ID"]
rows = []
for path in Path(r"C:\Users\dell\.codex\sessions\2026\10\16").glob("*.jsonl"):
    with path.open(encoding="utf-8") as stream:
        first = stream.readline()
        try:
            event = json.loads(first)
        except ValueError:
            continue
        if event.get("type") != "session_meta":
            continue
        meta = event["payload"]
        source = meta.get("source", {})
        if not isinstance(source, dict):
            continue
        spawn = source.get("subagent", {}).get("thread_spawn", {})
        if spawn.get("parent_thread_id") != parent_id:
            continue
        item = {"session_id": meta.get("id"), "session_meta_timestamp": event.get("timestamp"),
                "agent_path": spawn.get("agent_path"), "parent_thread_id": parent_id,
                "cwd": meta.get("cwd"), "cli_version": meta.get("cli_version"),
                "model_provider": meta.get("model_provider"), "turn_contexts": []}
        for line in stream:
            event = json.loads(line)
            if event.get("type") == "turn_context":
                value = event["payload"]
                item["turn_contexts"].append({"timestamp": event.get("timestamp"), **{k: value.get(k) for k in ["model", "effort", "reasoning_effort", "turn_id"] if k in value}})
        rows.append(item)
output = {"observed_at_utc": datetime.now(timezone.utc).isoformat(), "RUN_ID": parent_id,
          "evidence_level": "Actual local native session_meta and turn_context; not a separate server weight attestation",
          "children": sorted(rows, key=lambda item: item["agent_path"])}
target = G / "runtime/CHILD_MODEL_EVIDENCE.json"
target.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(output, ensure_ascii=False, indent=2))
