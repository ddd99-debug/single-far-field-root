"""Export actual native interface events without decrypting protected text."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / "native/generation"
OUT = G / "runtime/TRANSCRIPT_EVIDENCE"
OUT.mkdir(parents=True, exist_ok=True)
subprocess.run([sys.executable, str(R / "capture_lifecycle.py")], check=True, stdout=subprocess.DEVNULL)
source = R / "NATIVE_MAIN.events.jsonl"
index, events, control_events = [], [], []
for number, raw in enumerate(source.read_bytes().splitlines(), 1):
    try:
        event = json.loads(raw)
    except ValueError:
        continue
    item = event.get("item", {})
    if event.get("type") != "item.completed" or item.get("type") != "mcp_tool_call":
        continue
    events.append(raw)
    name = item.get("tool", "unknown")
    if name != "search_arxiv_theorems":
        control_events.append(raw)
    index.append({"source_line": number, "item_id": item.get("id"), "tool": name,
                  "event_sha256": hashlib.sha256(raw).hexdigest(), "status": item.get("status")})
(OUT / "ACTUAL_MAIN_MCP_EVENTS.jsonl").write_bytes(b"\n".join(events) + b"\n")
(OUT / "ACTUAL_CONTROL_MCP_EVENTS.jsonl").write_bytes(b"\n".join(control_events) + b"\n")
life = R / "NATIVE_ROLE_LIFECYCLE_OBSERVED.json"
(OUT / life.name).write_bytes(life.read_bytes())
session = Path(r"C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T11-01-49-01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.jsonl")
call_ids, protected_events = set(), []
for raw in session.read_bytes().splitlines():
    try:
        item = json.loads(raw).get("payload", {})
    except ValueError:
        continue
    if item.get("namespace") == "collaboration" or item.get("name", "").startswith("collaboration."):
        call_ids.add(item.get("call_id"))
        protected_events.append(raw)
    elif item.get("call_id") in call_ids and item.get("type", "").endswith("_output"):
        protected_events.append(raw)
(OUT / "PROTECTED_COLLABORATION_LOCAL.jsonl").write_bytes(b"\n".join(protected_events) + b"\n")
data = {"captured_at_utc": datetime.now(timezone.utc).isoformat(), "source": str(source),
        "method": "Exact completed MCP event lines, including original queries/arguments and original returned contents; no replay",
        "entries": index,
        "protected_payload_local_file": "PROTECTED_COLLABORATION_LOCAL.jsonl",
        "protected_payload_event_count": len(protected_events),
        "collaboration_prompt_limit": "Complete actual protected call/return event bytes are preserved locally in PROTECTED_COLLABORATION_LOCAL.jsonl, but provider-protected message text is not available in clear text. Hashes and actual role-interface returns do not substitute for complete cleartext prompts. Native main/author/reviewer PROMPT.md files and any verbatim exports from their active history are separate evidence."}
(OUT / "INDEX.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(OUT / "README.md").write_text("# Actual transcript evidence\n\nOriginal completed native MCP events (including first search responses) are exported byte-for-byte from this RUN_ID's CLI event log. This is not a replay.\n\nComplete protected collaboration call/return event bytes are retained locally in PROTECTED_COLLABORATION_LOCAL.jsonl. Only sanitized lifecycle fields and hashes are intended for publication. Some message text is provider-protected; its cleartext is unavailable from the exported interface. Do not label protected bytes or hashes as complete cleartext dispatches. Full initial prompts and reviewer prompts exist in their task files. Any missing follow-up text may be saved verbatim from the native main's active history if still available; a later reconstruction must be labeled as such.\n", encoding="utf-8")
print(json.dumps({"actual_mcp_events": len(events), "search_events": sum(x["tool"] == "search_arxiv_theorems" for x in index), "path": str(OUT)}, ensure_ascii=False))
