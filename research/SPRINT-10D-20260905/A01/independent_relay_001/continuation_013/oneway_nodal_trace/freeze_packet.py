"""Freeze this independent private packet; do not modify author originals."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

checks = []
for row in read_json(ROOT / "READ_MANIFEST.json"):
    p = ROOT / "snapshot" / row["path"]
    data = p.read_bytes()
    actual = {"path": p.relative_to(ROOT).as_posix(),
              "bytes": len(data), "sha256": sha(data)}
    actual["matches_captured_bytes_and_sha"] = (
        len(data) == row["bytes"] and sha(data) == row["sha256"])
    if not actual["matches_captured_bytes_and_sha"]:
        raise AssertionError(actual)
    checks.append(actual)

source_checks = []
for row in read_json(ROOT / "SOURCE_MANIFEST.json"):
    p = ROOT / "sources" / row["name"]
    data = p.read_bytes()
    actual = {"path": p.relative_to(ROOT).as_posix(),
              "bytes": len(data), "sha256": sha(data)}
    actual["matches_downloaded_bytes_and_sha"] = (
        len(data) == row["bytes"] and sha(data) == row["sha256"])
    if not actual["matches_downloaded_bytes_and_sha"]:
        raise AssertionError(actual)
    source_checks.append(actual)

arithmetic = read_json(ROOT / "EXACT_ALGEBRA.json")
raw_output = read_json(ROOT / "EXACT_ALGEBRA.stdout.log")
assert arithmetic == raw_output
assert arithmetic["all_equal"]
assert arithmetic["check_count"] == 16
assert arithmetic["script_sha256"] == sha(
    (ROOT / "check_exact_algebra.py").read_bytes())

required = ["STATEMENT.md", "PROOF.md", "SOURCES_AND_PROVENANCE.md",
            "NEXT_NATIVE_INPUT.md", "check_exact_algebra.py",
            "EXACT_ALGEBRA.json", "EXACT_ALGEBRA.stdout.log",
            "READ_MANIFEST.json", "SOURCE_MANIFEST.json"]
for name in required:
    data = (ROOT / name).read_bytes()
    assert data and b"\x00" not in data
    data.decode("utf-8-sig")

report = {
    "sealed_utc": datetime.now(timezone.utc).isoformat(),
    "status": "independent analytic candidate; no fresh native verification",
    "scope": "one-way, plane, finite-jet, norm-cost, and regular-wall reduction",
    "snapshot_count": len(checks),
    "snapshot_checks": checks,
    "private_primary_source_count": len(source_checks),
    "private_primary_source_checks": source_checks,
    "exact_rational_check_count": arithmetic["check_count"],
    "exact_arithmetic_json_matches_stdout": arithmetic == raw_output,
    "exact_arithmetic_script_hash_matches": True,
    "scope_exclusions": [
        "general curved critical graph trace injectivity",
        "strict-hemisphere complete bounded zero-wall question",
        "global factorization and Fourier support of factors",
        "original fixed-plane physical inverse scattering",
    ],
}
(ROOT / "INTEGRITY_REPORT.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8")

files = sorted(p for p in ROOT.rglob("*")
               if p.is_file() and p.name != "CHECKSUMS.sha256")
lines = [f"{sha(p.read_bytes())}  {p.relative_to(ROOT).as_posix()}"
         for p in files]
manifest = ROOT / "CHECKSUMS.sha256"
manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
for line in manifest.read_text(encoding="utf-8").splitlines():
    digest, relative = line.split("  ", 1)
    assert sha((ROOT / relative).read_bytes()) == digest

handoff = {
    "directory": str(ROOT),
    "sealed_file_count_excluding_manifest": len(files),
    "snapshot_count": len(checks),
    "private_source_count": len(source_checks),
    "exact_rational_checks": arithmetic["check_count"],
    "manifest_verified": True,
    "key_files": [
        {"path": str(ROOT / name),
         "bytes": (ROOT / name).stat().st_size,
         "sha256": sha((ROOT / name).read_bytes())}
        for name in ["STATEMENT.md", "PROOF.md", "NEXT_NATIVE_INPUT.md",
                     "READ_MANIFEST.json", "SOURCE_MANIFEST.json",
                     "INTEGRITY_REPORT.json", "CHECKSUMS.sha256"]
    ],
}
print(json.dumps(handoff, ensure_ascii=False, indent=2))

