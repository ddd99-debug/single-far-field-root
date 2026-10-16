"""Read only the new native main's actual role-interface receipts."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parent
BINDING = json.loads((R / "PROJECT_BINDING.json").read_text(encoding="utf-8"))
SESSION = Path(r"C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T11-01-49-01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.jsonl")
assert BINDING["RUN_ID"] in SESSION.name
calls, rows = {}, []


def clean(value):
    if isinstance(value, dict):
        return {key: clean(item) for key, item in value.items()}
    if isinstance(value, list):
        return [clean(item) for item in value]
    if isinstance(value, str):
        if value.startswith("gAAAA"):
            return {"provider_protected": True, "sha256": hashlib.sha256(value.encode()).hexdigest()}
        if value.startswith(("{", "[")):
            try:
                return clean(json.loads(value))
            except (ValueError, TypeError):
                pass
    return value


for line in SESSION.read_text(encoding="utf-8").splitlines():
    event = json.loads(line)
    value = event.get("payload", {})
    name, namespace = value.get("name", ""), value.get("namespace", "")
    if namespace == "collaboration" or name.startswith("collaboration."):
        call_id = value.get("call_id")
        calls[call_id] = name
        arg = value.get("arguments", value.get("input", ""))
        protected = "gAAAA" in str(arg)
        item = {"timestamp": event.get("timestamp"), "kind": "call", "name": name, "call_id": call_id,
                "arguments_protected": protected, "arguments_sha256": hashlib.sha256(str(arg).encode()).hexdigest()}
        item["arguments"] = clean(arg)
        rows.append(item)
    elif value.get("call_id") in calls and value.get("type", "").endswith("_output"):
        output = value.get("output", "")
        rows.append({"timestamp": event.get("timestamp"), "kind": "actual_return", "name": calls[value["call_id"]],
                     "call_id": value["call_id"], "output": clean(output), "output_sha256": hashlib.sha256(str(output).encode()).hexdigest()})
target = R / "NATIVE_ROLE_LIFECYCLE_OBSERVED.json"
target.write_text(json.dumps({"RUN_ID": BINDING["RUN_ID"], "scope": "Only this new native main; protected arguments are hashed, not decrypted or published", "records": rows}, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"records": len(rows), "recent": rows[-8:]}, ensure_ascii=False, indent=2))
