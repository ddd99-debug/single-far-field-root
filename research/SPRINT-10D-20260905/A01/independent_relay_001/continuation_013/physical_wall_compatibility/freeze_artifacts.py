"""One-time freeze, or strictly read-only --check. Standard library only."""
from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

root = Path.cwd().resolve()
pid = "relay001/continuation_013_postcomparison"
out = root / "results" / pid
manifest = out / "CHECKSUMS.sha256"
receipt = out / "FREEZE_RECEIPT.json"

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def checked_path(base, rel):
    candidate = (base / rel).resolve()
    if not candidate.is_relative_to(root):
        raise RuntimeError("Manifest path outside the workspace")
    return candidate

def check_manifest(path, base):
    count = 0
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        expected, rel = line.split("  ", 1)
        target = checked_path(base, rel)
        if digest(target) != expected:
            raise RuntimeError("Digest mismatch: " + rel)
        count += 1
    return count

old = root / "results/relay001/continuation_013/CHECKSUMS.sha256"
helper = out / "shape_compatibility/CHECKSUMS.sha256"
old_count = check_manifest(old, root)
helper_count = check_manifest(helper, helper.parent)

if "--check" in sys.argv:
    count = check_manifest(manifest, root)
    rec = json.loads(receipt.read_text(encoding="utf-8"))
    assert rec["manifest_sha256"] == digest(manifest)
    assert rec["entries"] == count
    print(json.dumps({"mode": "read-only check", "entries": count,
                      "all_match": True, "first_pass_entries": old_count,
                      "first_pass_all_match": True,
                      "helper_entries": helper_count, "helper_all_match": True,
                      "manifest_sha256": digest(manifest)}, indent=2))
    raise SystemExit(0)

if manifest.exists() or receipt.exists():
    raise RuntimeError("Refusing to overwrite an existing freeze")

paths = set()
for folder in [out, root / "memory" / pid, root / "data" / (pid + ".refs")]:
    for path in folder.rglob("*"):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            paths.add(path.resolve())
for rel in ["logs/" + pid + "/exact_shape_tests.stdout.json",
            "logs/" + pid + "/preservation_check.json",
            "data/" + pid + ".md", "AGENTS.md",
            "results/relay001/continuation_013/CHECKSUMS.sha256"]:
    paths.add(checked_path(root, rel))
paths.discard(manifest.resolve())
paths.discard(receipt.resolve())
rows = []
for path in sorted(paths, key=lambda p: str(p.relative_to(root)).replace("\\", "/")):
    if not path.is_relative_to(root):
        raise RuntimeError("Freeze source outside workspace")
    rel = str(path.relative_to(root)).replace("\\", "/")
    if path.name in {"native.log", "run_status.json"}:
        raise RuntimeError("Live runtime file selected")
    rows.append(digest(path) + "  " + rel)
manifest.write_text("\n".join(rows) + "\n", encoding="utf-8")
count = check_manifest(manifest, root)
rec = {
    "problem_id": pid,
    "frozen_utc": datetime.now(timezone.utc).isoformat(),
    "entries": count,
    "manifest_sha256": digest(manifest),
    "all_entries_verified": True,
    "first_pass_entries_verified": old_count,
    "first_pass_unchanged": True,
    "helper_entries_verified": helper_count,
    "native_verifier_requested": False,
    "original_goal_resolved": False,
    "live_runtime_excluded": ["native.log", "run_status.json", "all unspecified runtime logs"],
    "receipt_excluded_from_manifest": True,
    "noncyclic": True
}
receipt.write_text(json.dumps(rec, indent=2), encoding="utf-8")
print(json.dumps(rec, indent=2))
