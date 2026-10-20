"""C152 actual frozen-wire check; no old acceptance or artificial failure."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

A = Path(__file__).resolve().parents[1]
P = A / "native/generation/results/c152/review_001"
sha = lambda b: hashlib.sha256(b).hexdigest()
ready = json.loads((P / "REVIEW_READY").read_bytes())
raw = (P / "REQUEST.json").read_bytes()
req = json.loads(raw)
assert sha(raw) == ready["request_sha256"]
assert req["statement"].encode("utf-8") == (P / "STATEMENT.md").read_bytes()
assert req["proof"].encode("utf-8") == (P / "PROOF.md").read_bytes()
for line in (P / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
    digest, rel = line.split("  ", 1)
    target = (P / rel).resolve()
    assert target.is_relative_to(P.resolve())
    assert sha(target.read_bytes()) == digest
bindings = json.loads((P / "DEPENDENCY_BINDINGS.json").read_bytes())
N = A / "native/generation"
for row in bindings["bindings"]:
    body = (N / row["frozen_copy"]).read_bytes()
    assert len(body) == row["bytes"] and sha(body) == row["sha256"]
    assert body.decode("utf-8-sig") in req["proof"]
with (P / "NATIVE_REQUEST.json").open("xb") as f:
    f.write(raw)
record = {
    "at": datetime.now(timezone.utc).isoformat(),
    "status": "PASS_ACTUAL_CONSUMED_STATEMENT_AND_PROOF",
    "author_request_sha256": sha(raw),
    "native_request_sha256": sha((P / "NATIVE_REQUEST.json").read_bytes()),
    "native_request_bytes": len(raw),
    "statement_sha256": sha((P / "STATEMENT.md").read_bytes()),
    "proof_sha256": sha((P / "PROOF.md").read_bytes()),
    "dependency_body_count": len(bindings["bindings"]),
    "all_complete_bodies_inside_consumed_proof": True,
    "native_copy_exact_original_bytes": True,
    "newline_or_mathematical_changes": False,
    "native_verdict": "PENDING_ACTUAL_RETURN",
    "excluded": ["HIGH_FREQUENCY_TEST", "general T_QN or CB", "all-frequency all-radius exclusion"],
}
with (P / "WIRE_REQUEST_BINDING.json").open("x", encoding="utf-8") as f:
    json.dump(record, f, ensure_ascii=False, indent=2)
with (A / "runtime/UNEXECUTED_LEGACY_ADAPTERS.json").open("x", encoding="utf-8") as f:
    json.dump({
        "at": record["at"],
        "files": ["prepare_review_001.py", "bind_native_review_001.py"],
        "status": "UNEXECUTED_COPIED_TEMPLATES_NOT_C152_EVIDENCE",
        "reason": "These preserve old C151-specific packaging and acceptance text and must not be executed for C152.",
        "replacement": "prepare_review_002.py for C152 byte-exact wire validation; fresh binding adapter will use the actual C152 return.",
    }, f, indent=2)
print(json.dumps(record))
