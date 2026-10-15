"""Measure supplied C141 source bytes; no network, models, or mutation of sources."""
from pathlib import Path
import hashlib
import json

ROOT = Path.cwd().resolve()
REFS = ROOT / "data" / "c141.refs"
OUT = ROOT / "results" / "c141"

def measure(path):
    data = path.read_bytes()
    return {
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob_sha1": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

bindings = json.loads((REFS / "SOURCE_BINDINGS.json").read_text(encoding="utf-8"))
checks = []
for entry in bindings["sources"]:
    measured = measure(REFS / entry["local_name"])
    checks.append({**entry, "measured": measured,
                   "matches": all(measured[key] == entry[key] for key in measured)})

request = json.loads((REFS / "C048_req1.json").read_text(encoding="utf-8"))
exact_request = {
    "statement_matches": request["statement"] == (REFS / "C048_S.md").read_text(encoding="utf-8"),
    "proof_matches": request["proof"] == (REFS / "C048_P.md").read_text(encoding="utf-8"),
}
notes = []
for path in sorted(REFS.glob("COORDINATOR_*.md")):
    notes.append({"local_name": path.name, "status": "AUTHOR_RESEARCH_NOT_ACCEPTED", **measure(path)})

result = {
    "claim": "Local bytes match supplied fixed bindings; no fresh remote authentication claimed.",
    "all_match": all(item["matches"] for item in checks),
    "sources": checks,
    "C048_request_1": exact_request,
    "coordinator_notes": notes,
    "input": {"local_name": "data/c141.md", **measure(ROOT / "data" / "c141.md")},
}
(OUT / "SOURCE_CHECK.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"all_match": result["all_match"], "count": len(checks), "C048_request_1": exact_request,
                  "coordinator_notes": len(notes)}, ensure_ascii=False))
