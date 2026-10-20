from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
P = A / "native/generation/results/c151/review_001"
sha = lambda b: hashlib.sha256(b).hexdigest()
manifest = json.loads((P / "PACKET_SHA256.json").read_bytes())
checked = []
for row in manifest["files"]:
    b = (P / row["path"]).read_bytes()
    assert len(b) == row["bytes"] and sha(b) == row["sha256"], row["path"]
    checked.append(row)
request = json.loads((P / "REQUEST.json").read_bytes())
assert request["statement"] == (P / "STATEMENT.md").read_text(encoding="utf-8")
proof = (P / "PROOF.md").read_text(encoding="utf-8")
d3 = (P / "DEPENDENCY_SRC_003.txt").read_text(encoding="utf-8")
d4 = (P / "DEPENDENCY_SRC_004.txt").read_text(encoding="utf-8")
assert proof in request["proof"]
assert d4 in request["proof"]
assert d3 in d4
for row in json.loads((P / "DEPENDENCY_BINDINGS.json").read_bytes())["bindings"]:
    b = (P / ("DEPENDENCY_" + row["id"] + ".txt")).read_bytes()
    assert b == (A / "native/generation" / row["source_path"]).read_bytes()
    assert sha(b) == row["sha256"]
reg = json.loads((A / "runtime/ROLE_REGISTRY.json").read_bytes())
assert reg["native_verifications_inflight"] == 0
assert not (P / "NATIVE_CALL_STARTED.json").exists()
record = {
    "at": datetime.now(timezone.utc).isoformat(),
    "status": "PASS",
    "checked_files": checked,
    "request_statement_exact": True,
    "new_proof_and_complete_dependency_text_in_request": True,
    "dependency_003_exactly_contained_in_004": True,
    "original_dependency_bytes_identical": True,
    "mathematical_verdict": "NOT_A_BYTE_CHECK_CONCLUSION",
    "request_sha256": sha((P / "REQUEST.json").read_bytes()),
    "native_verifications_inflight_before": 0,
}
out = P / "PRE_SUBMISSION_BYTE_CHECK.json"
with out.open("x", encoding="utf-8") as f:
    json.dump(record, f, indent=2)
print(json.dumps({k: v for k, v in record.items() if k != "checked_files"}))
