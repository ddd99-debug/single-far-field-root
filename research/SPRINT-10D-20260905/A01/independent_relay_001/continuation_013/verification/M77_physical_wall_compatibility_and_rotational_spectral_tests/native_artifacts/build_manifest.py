"""Build a one-way static SHA256 manifest; use only installed Python stdlib."""
from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parent
assert BASE.name == "20260909T080955Z_2ee7ec0415d4"
ROOT_FILES = [
    "INPUT_PACKET_SNAPSHOT.md",
    "AUDIT_STEPS.md", "RESULT.md", "STATE_DELTA.json", "DEPENDENCY_GRAPH.mmd",
    "verification.json", "SCHEMA_VALIDATION.json", "MEMORY_SNAPSHOT.json",
    "EXECUTION_RECORD.json", "exact_shape_tests.py", "exact_mode_test.py",
    "EXACT_SHAPE_STDOUT.log", "EXACT_MODE_STDOUT.log", "EXACT_MODE_OUTPUT.json",
    "build_manifest.py", "MANIFEST_POLICY.json",
]
STATIC_DIRS = ["refs", "potthast_audit", "spectral_audit"]
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def safe_child(base, rel):
    path = (base / rel).resolve()
    assert path.is_relative_to(base.resolve()), str(path)
    return path

payload = json.loads((BASE / "verification.json").read_text(encoding="utf-8"))
report = payload["verification_report"]
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
assert set(report) == {"summary", "critical_errors", "gaps"}
assert payload["verdict"] == "correct"
assert report["critical_errors"] == [] and report["gaps"] == []
assert payload["repair_hints"] == ""
mode = json.loads((BASE / "EXACT_MODE_OUTPUT.json").read_text(encoding="utf-8"))
assert mode["assertions_passed"] == 7007
assert mode["degrees_checked"] == [0, 80]
shape = json.loads((BASE / "EXACT_SHAPE_STDOUT.log").read_text(encoding="utf-8-sig"))
assert shape["assertions_passed"] is True
assert shape["even_third_minus_odd_second_lower_bound"] == "140/27"
snapshot = json.loads((BASE / "MEMORY_SNAPSHOT.json").read_text(encoding="utf-8"))
for channel in ("statement_checks", "reference_checks"):
    for entry in snapshot["channels"][channel]["items"]:
        record = entry["record"]
        assert not record.get("critical_errors", [])
        assert not record.get("critical_error")
        assert not record.get("gaps", [])
assert snapshot["channels"]["statement_checks"]["count"] == 35

files = [safe_child(BASE, rel) for rel in ROOT_FILES]
for dirname in STATIC_DIRS:
    files.extend(p for p in safe_child(BASE, dirname).rglob("*") if p.is_file())
files = sorted(set(files), key=lambda p: p.relative_to(BASE).as_posix())
assert all(p.is_file() for p in files)
manifest = BASE / "CHECKSUMS.sha256"
assert manifest not in files
assert BASE / "CHECKSUM_VALIDATION.json" not in files
assert all(p.relative_to(BASE).as_posix() not in ("log.md", "prompt.md") for p in files)

nested_count = 0
for nested in (p for p in files if p.name == "CHECKSUMS.sha256"):
    for line in nested.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        expected, sep, rel = line.partition("  ")
        assert sep
        child = safe_child(nested.parent, rel)
        assert child != nested
        assert digest(child) == expected.lower(), rel
        nested_count += 1

manifest.write_text(
    "".join(f"{digest(path)}  {path.relative_to(BASE).as_posix()}\n" for path in files),
    encoding="utf-8",
)
checked = 0
for line in manifest.read_text(encoding="utf-8").splitlines():
    expected, sep, rel = line.partition("  ")
    assert sep
    path = safe_child(BASE, rel)
    assert digest(path) == expected, rel
    checked += 1

validation = {
    "status": "passed",
    "manifest": "CHECKSUMS.sha256",
    "manifest_sha256": digest(manifest),
    "static_files_verified": checked,
    "nested_static_entries_verified": nested_count,
    "native_output_schema_and_zero_issue_rule_verified": True,
    "statement_checks": 35,
    "reference_checks": snapshot["channels"]["reference_checks"]["count"],
    "exact_mode_assertions": 7007,
    "cycle_policy": "This postmanifest validation is not in the root manifest. Root manifest includes nested manifest, whose entries are confined to its own subfolder and exclude itself. Runtime-owned live logs and memory are excluded.",
    "root_runtime_files_excluded": ["log.md", "prompt.md", "all unlisted root runtime files"],
}
(BASE / "CHECKSUM_VALIDATION.json").write_text(json.dumps(validation, indent=2) + "\n", encoding="utf-8")
print(json.dumps(validation, indent=2))

