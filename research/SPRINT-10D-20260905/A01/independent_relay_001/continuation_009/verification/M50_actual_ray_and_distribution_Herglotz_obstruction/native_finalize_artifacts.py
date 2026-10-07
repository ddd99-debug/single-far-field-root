"""Verify the saved native output and hash this run's immutable audit artifacts."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
payload=json.loads((ROOT/"verification.json").read_text(encoding="utf-8"))
assert set(payload)=={"verification_report","verdict","repair_hints"}
report=payload["verification_report"]
assert set(report)=={"summary","critical_errors","gaps"}
assert report["critical_errors"]==[] and report["gaps"]==[]
assert payload["verdict"]=="correct" and payload["repair_hints"]==""
required=["RESULT.md","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd","root_statement_checks.json",
          "herglotz_audit.md","two_saddle_audit.md","replay_comparison.json",
          "references/reference_checks.json","references/arxiv_search_raw.json"]
assert all((ROOT/p).is_file() for p in required)
# Native prompt/log are supplied runtime artifacts and may still be appended.
exclude={"CHECKSUMS.sha256","prompt.md","log.md"}
files=sorted(p for p in ROOT.rglob("*") if p.is_file() and p.relative_to(ROOT).as_posix() not in exclude)
lines=[hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.relative_to(ROOT).as_posix() for p in files]
(ROOT/"CHECKSUMS.sha256").write_text("\n".join(lines)+"\n",encoding="utf-8")
for p,line in zip(files,lines):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==line.split()[0]
print(json.dumps({"saved_output":"verified","verdict":payload["verdict"],"hashed_artifacts":len(files),
                  "verification_sha256":hashlib.sha256((ROOT/"verification.json").read_bytes()).hexdigest()}))

