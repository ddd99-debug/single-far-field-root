"""Freeze only explicitly enumerated static audit evidence and verify it."""
from pathlib import Path
import hashlib
import json
ROOT=Path(__file__).resolve().parent
NAMES=[
"INPUT_PACKET.md","FOUNDATIONS.md","SEARCH_RECORDS.json",
"statement_checks.json","reference_checks.json","failed_checks.json",
"events.json","verification_reports.json",
"audit_exact.py","audit_exact.attempt1.py",
"audit_exact.stdout.log","audit_exact.stderr.log",
"audit_exact.attempt1.stdout.log","audit_exact.attempt1.stderr.log",
"audit_exact.attempt2.stdout.log","audit_exact.attempt2.stderr.log",
"exact_checks.json","exact_checks.attempt1.json",
"RESULT.md","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd","MANIFEST_POLICY.md",
"verification.json","finalize_manifest.py","finalize_manifest.attempt1.py",
"manifest.attempt1.stdout.log","manifest.attempt1.stderr.log"
]
assert len(NAMES)==len(set(NAMES))
assert "CHECKSUMS.sha256" not in NAMES and "log.md" not in NAMES and "prompt.md" not in NAMES
for name in NAMES:
    p=ROOT/name
    assert p.is_file(),name
    assert p.resolve().parent==ROOT
packet=(ROOT/"INPUT_PACKET.md").read_bytes()
assert packet==(ROOT/"prompt.md").read_bytes(),"Input changed during audit"
assert hashlib.sha256(packet).hexdigest()=="bd58ff0fbb835ba400c97fe89a2c993f033e1823db594a1e193f3294f2ab27b4"
report=json.loads((ROOT/"verification.json").read_text(encoding="utf-8"))
assert set(report)=={"verification_report","verdict","repair_hints"}
assert report["verdict"]=="correct" and report["repair_hints"]==""
assert report["verification_report"]["critical_errors"]==[]
assert report["verification_report"]["gaps"]==[]
for name,count in [("statement_checks.json",94),("reference_checks.json",4)]:
    data=json.loads((ROOT/name).read_text(encoding="utf-8"))
    assert data["count"]==count==len(data["items"])
    for entry in data["items"]:
        assert entry["record"].get("critical_errors",[])==[]
        assert entry["record"].get("gaps",[])==[]
exact=json.loads((ROOT/"exact_checks.json").read_text(encoding="utf-8"))
assert exact["count"]==52 and exact["failed"]==[]
old=json.loads((ROOT/"exact_checks.attempt1.json").read_text(encoding="utf-8"))
assert old["count"]==52 and len(old["failed"])==1
before=(ROOT/"audit_exact.attempt1.py").read_bytes()
after=(ROOT/"audit_exact.py").read_bytes()
assert after.endswith(b"\n") and not after.endswith(b"\n\n")
assert before.endswith(b"\n\n") and not before.endswith(b"\n\n\n")
assert after.replace(b"4:F(5815,16)",b"4:F(2945,8)")+b"\n"==before
assert (ROOT/"audit_exact.attempt1.stdout.log").read_bytes()==(ROOT/"audit_exact.stdout.log").read_bytes()
assert (ROOT/"audit_exact.attempt1.stderr.log").read_bytes()==(ROOT/"audit_exact.stderr.log").read_bytes()
assert "failures=1" in (ROOT/"audit_exact.attempt1.stdout.log").read_text(encoding="utf-8")
assert "failures=0" in (ROOT/"audit_exact.attempt2.stdout.log").read_text(encoding="utf-8")
lines=[]
for name in sorted(NAMES):
    lines.append(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()+"  "+name)
manifest=ROOT/"CHECKSUMS.sha256"
manifest.write_text("\n".join(lines)+"\n",encoding="utf-8")
for line in manifest.read_text(encoding="utf-8").splitlines():
    digest,name=line.split("  ",1)
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
print(json.dumps({
"verification_json_valid":True,
"unchanged_complete_input_packet":True,
"statement_checks":94,
"reference_checks":4,
"passing_exact_checks":52,
"failed_attempt_preserved":True,
"static_files_hashed_and_verified":len(NAMES),
"runtime_owned_logs_excluded":True,
"self_reference_excluded":True,
"terminal_scope":"bounded countertest only; original problems unresolved"
},indent=2))
