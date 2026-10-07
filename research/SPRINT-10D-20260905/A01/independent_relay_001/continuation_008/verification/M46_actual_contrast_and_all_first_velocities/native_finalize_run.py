"""Validate immutable run artifacts and record their SHA256 hashes. No mathematics is inferred."""
from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

root = Path(__file__).resolve().parent
target = root / "verification.json"
payload = json.loads(target.read_text(encoding="utf-8-sig"))
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
report = payload["verification_report"]
assert set(report) == {"summary", "critical_errors", "gaps"}
assert isinstance(report["summary"], str) and report["summary"]
assert report["critical_errors"] == [] and report["gaps"] == []
assert payload["verdict"] == "correct" and payload["repair_hints"] == ""
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(root / "prompt.md") == "df74fa762ed4ca15d717d70d19b5ecf8fea78fb1ba11c486c79e5d5dc0afaf63"
for required in ["RESULT.md","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd","SEQUENTIAL_AUDIT.md",
                 "STATEMENT_CHECKS_SNAPSHOT.json","REFERENCE_CHECKS_SNAPSHOT.json"]:
    assert (root / required).is_file()
state = json.loads((root/"STATE_DELTA.json").read_text(encoding="utf-8"))
assert state["lane_verdict"] == "PROVED" and state["verification_verdict"] == "correct"
statements = json.loads((root/"STATEMENT_CHECKS_SNAPSHOT.json").read_text(encoding="utf-8"))
references = json.loads((root/"REFERENCE_CHECKS_SNAPSHOT.json").read_text(encoding="utf-8"))
for snapshot in [statements,references]:
    for item in snapshot["items"]:
        assert not item["record"].get("critical_errors", [])
        assert not item["record"].get("gaps", [])
record = {"timestamp_utc":datetime.now(timezone.utc).isoformat(),
          "verification_sha256":digest(target),
          "prompt_sha256":digest(root/"prompt.md"),
          "statement_location_groups":len(statements["items"]),
          "external_reference_groups":len(references["items"]),
          "validation":"All required output keys, strict verdict rule, input binding and supporting artifacts verified",
          "checksum_exclusions":["CHECKSUMS.sha256 itself","log.md (live native session log)"]}
(root/"FINALIZATION.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
files = sorted((p for p in root.rglob("*") if p.is_file()
                and p != root/"CHECKSUMS.sha256" and p != root/"log.md"),
               key=lambda p:p.relative_to(root).as_posix())
lines = [digest(p)+"  "+p.relative_to(root).as_posix() for p in files]
(root/"CHECKSUMS.sha256").write_text("\n".join(lines)+"\n",encoding="utf-8")
for p,line in zip(files,lines):
    assert digest(p) == line.split("  ",1)[0]
print(json.dumps({"verification":"correct","hashed_files":len(files),
                  "verification_sha256":digest(target),
                  "statement_location_groups":len(statements["items"]),
                  "checksums":"CHECKSUMS.sha256"}))

