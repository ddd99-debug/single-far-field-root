"""Run with Python 3 in the extracted folder. Checks provenance and bytes only."""
from hashlib import sha256
from pathlib import Path
import csv
import json
import sys

if not __debug__:
    sys.exit("Run without -O")
base = Path(__file__).resolve().parent
def require_sha(b):
    return sha256(b).hexdigest()
def obj(p):
    return json.loads(p.read_bytes())
def rec(name):
    return [json.loads(s)["record"] for s in (base/name).read_bytes().splitlines() if s]
def digest(f):
    return require_sha(f.read_bytes())

rows = (base/"SHA256SUMS.txt").read_text(encoding="utf8").splitlines()
files = set()
for row in rows:
    h, name = row.split("  ", 1)
    path = (base/name).resolve()
    assert base in path.parents and name not in files and digest(path) == h, name
    files.add(name)
assert files == {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()
                 and p.name not in ("CB-N2SW-20261218.zip", "SHA256SUMS.txt")
                 and "__pycache__" not in p.parts}
s = obj(base/"status.json")
scope = obj(base/"scope.json")
assert s["status"] == "INCOMPLETE — OPEN" and s["paused"]
assert s["attempts"] == [r["id"] for r in rec("native/sw/subgoals.jsonl")] == ["W","J","K","D","S","E","C","H"]
assert {r["branch_id"] for r in rec("native/sw/failed_paths.jsonl")} >= set(s["attempts"])
assert not s["main_candidate_submitted"] and not s["exact_counterexample"] and not s["formalized"]
assert s["prior_queue_resumed"] == scope["prior_queue_resumed"] == scope["old_goal_resumed"] == False
assert scope["baseline"] == "5edff6c380ea448135e60699fe53b33f6a944fce"
with (base/"sources.tsv").open("r",encoding="utf8", newline="") as f:
    for r in csv.DictReader(f,delimiter="\t"):
        assert len(r["sha256"]) == 64 and r["commit"] == scope["baseline"]
assert digest(base/"prompt.txt") == "e41fba48856e38b24d811477f6c0fb762851d78655b353b7fe97a071259d7eb6"
assert not (base/"native/sw/verification_reports.jsonl").exists()
assert any(r.get("id")=="physical-gap" and r["proof"].encode("utf8")==(base/"physical-gap.md").read_bytes() for r in rec("native/sw/proof_steps.jsonl"))
assert len(s["reviews"]) == 9
assert {z for z,q in s["reviews"].items() if q["verdict"]=="wrong"} == {"review-kernel","review-extra"}
assert set(s["superseded"])=={"review-kernel","review-extra","review-dipole"}
assert set(s["usable_scopes"])=={"review-wall","review-grid","review-size","review-kernelv2","review-long","review-extrav2"}
assert all(s["reviews"][z]["verdict"]=="correct" for z in s["usable_scopes"])
def manuscript(tag):
    return (base/("review-"+tag)/"manuscript.md").read_bytes()
for key, parent in [("grid","wall"),("size","grid"),("kernel","wall"),("kernelv2","wall"),("extra","wall"),("extrav2","wall"),("long","wall")]:
    assert manuscript(key).startswith(manuscript(parent)), key
assert manuscript("extra") != manuscript("extrav2")
assert manuscript("kernel") != manuscript("kernelv2")
assert {z.name for z in base.glob("review-*")} == set(s["reviews"])
for tag, details in s["reviews"].items():
    d = base/tag
    b = obj(d/"binding.json")
    scope = obj(d/"scope.json")
    q = obj(d/"request.json")
    reply = obj(d/"return.json")
    result = obj(d/"verification.json")
    target = base/"native"/details["target"]
    for name, h in b["file_sha256"].items():
        assert digest(d/name) == h, (tag,name)
    assert result == obj(d/"response-body.json")
    assert details["run_id"] == b["run_id"]
    assert details["sha256_proof"] == scope["proof_sha256"]
    assert details["critical_error_count"] == len(result["verification_report"]["critical_errors"])
    assert details["gap_count"] == len(result["verification_report"]["gaps"])
    assert all(result[k] == reply[k] for k in ("verdict","verification_report","repair_hints"))
    assert result["verdict"] == details["verdict"] == b["verdict"]
    assert obj(target/"meta.json")["problem_id"] == scope["problem_id"]
    assert reply["statement"] == q["statement"] == (target/"statement.md").read_bytes().decode("utf8")
    assert reply in rec((target/"verification_reports.jsonl").relative_to(base))
    assert scope["statement_sha256"] == digest(target/"statement.md")
    assert q["proof"].encode("utf8") == (d/"manuscript.md").read_bytes()
    assert scope["proof_sha256"] == digest(d/"manuscript.md")
    prompt = (d/"prompt.md").read_text(encoding="utf8")
    assert b["run_id"] in prompt and q["proof"] in prompt and q["statement"] in prompt
    if result["verdict"] == "correct":
        assert not result["verification_report"]["critical_errors"]
        assert not result["verification_report"]["gaps"]
    print(tag, b["run_id"], result["verdict"], scope["scope"])
print("Archive integrity and input/output bindings OK. No mathematical verification performed by this script.")
