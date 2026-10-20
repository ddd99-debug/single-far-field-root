from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
P = A / "native/generation/results/c152/review_001"
sha = lambda b: hashlib.sha256(b).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
author_bytes = (P / "REQUEST.json").read_bytes()
author = json.loads(author_bytes)
failure = {
    "at": now(),
    "type": "NATIVE_WIRE_INPUT_MISMATCH",
    "author_request_sha256": sha(author_bytes),
    "statement_chars": len(author["statement"]),
    "proof_chars": len(author["proof"]),
    "cause": "Complete dependency text is in dependency_bodies; native run_codex_verification accepts only statement and proof.",
    "failed_check": "check_frozen_packet_001.py: assert d4 in request['proof']",
    "native_verification_started": False,
    "mathematical_verdict": "NONE",
    "frozen_author_bytes_changed": False,
}
with (P / "PRE_SUBMISSION_BYTE_CHECK_FAILURE_001.json").open("x", encoding="utf-8") as f:
    json.dump(failure, f, indent=2)

statement = (P / "STATEMENT.md").read_text(encoding="utf-8")
proof = (P / "PROOF.md").read_text(encoding="utf-8")
d3 = (P / "DEPENDENCY_SRC_003.txt").read_text(encoding="utf-8")
d4 = (P / "DEPENDENCY_SRC_004.txt").read_text(encoding="utf-8")
assert statement == author["statement"] and proof == author["proof"]
assert d3 in d4
dependencies = (P / "DEPENDENCIES.json").read_text(encoding="utf-8")
bindings = (P / "DEPENDENCY_BINDINGS.json").read_text(encoding="utf-8")
wire_proof = (
    "# Native independent review input\n\n"
    "Review only the following frozen restricted statement/proof, including "
    "the used premises in the complete supplied dependency text. Do not inherit "
    "an old verdict. The new claim is an initial period atlas and local estimates, "
    "not a new physical field domain, a longer Xi interval, T_QN or general CB. "
    "No formal verification is claimed.\n\n"
    + proof
    + "\n\n# Exact dependency scope\n\n```json\n"
    + dependencies + "\n```\n\n# Immutable source binding\n\n```json\n"
    + bindings + "\n```\n\n# Complete dependency SRC_004\n\n"
    "This contains the COMPLETE SRC_003 text, not an excerpt. The separately "
    "preserved original-byte copies are identified in the bindings above.\n\n"
    + d4
)
wire = {"statement": statement, "proof": wire_proof}
native_path = P / "NATIVE_REQUEST.json"
with native_path.open("x", encoding="utf-8", newline="\n") as f:
    json.dump(wire, f, ensure_ascii=False, indent=2)
    f.write("\n")
native_bytes = native_path.read_bytes()
roundtrip = json.loads(native_bytes)
assert roundtrip["statement"] == statement
assert proof in roundtrip["proof"] and d4 in roundtrip["proof"]
assert (P / "REQUEST.json").read_bytes() == author_bytes
for row in json.loads((P / "PACKET_SHA256.json").read_bytes())["files"]:
    data = (P / row["path"]).read_bytes()
    assert sha(data) == row["sha256"] and len(data) == row["bytes"]
record = {
    "at": now(),
    "author_request_sha256": sha(author_bytes),
    "native_request_file": native_path.name,
    "native_request_sha256": sha(native_bytes),
    "native_request_bytes": len(native_bytes),
    "statement_sha256": sha((P / "STATEMENT.md").read_bytes()),
    "new_proof_sha256": sha((P / "PROOF.md").read_bytes()),
    "dependency_sha256": sha((P / "DEPENDENCY_SRC_004.txt").read_bytes()),
    "complete_dependency_text_inside_actual_proof_argument": True,
    "source_text_CRLF_normalized_for_JSON_argument": True,
    "original_source_bytes_preserved_separately": True,
    "original_author_packet_byte_check": "PASS",
    "mathematical_edit": False,
    "mathematical_verdict": "PENDING_ACTUAL_NATIVE_RETURN",
}
with (P / "WIRE_REQUEST_BINDING.json").open("x", encoding="utf-8") as f:
    json.dump(record, f, indent=2)
with (P / "PRE_SUBMISSION_BYTE_CHECK.json").open("x", encoding="utf-8") as f:
    json.dump({"status": "PASS_ACTUAL_WIRE_REQUEST", **record}, f, indent=2)
print(json.dumps(record))
