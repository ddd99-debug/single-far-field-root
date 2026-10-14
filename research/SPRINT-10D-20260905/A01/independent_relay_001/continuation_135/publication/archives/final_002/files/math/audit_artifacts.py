"""Local byte readback only. No network, Git, services, or proof verdicts."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path.cwd().resolve()
OUT = ROOT / "results" / "c135"
REFS = ROOT / "data" / "c135.refs"


def checked(path):
    p = path.resolve()
    p.relative_to(ROOT)
    return p


def digest(path):
    data = checked(path).read_bytes()
    return len(data), hashlib.sha256(data).hexdigest()


records = []
for name in ("SOURCE_BINDINGS_001.json", "SOURCE_BINDINGS_002.json", "SOURCE_BINDINGS_003.json"):
    binding = json.loads(checked(REFS / name).read_text(encoding="utf-8-sig"))
    for entry in binding["files"]:
        size, sha = digest(REFS / entry["local"])
        records.append({
            "binding": name, "local": "data/c135.refs/" + entry["local"],
            "commit": entry["commit"], "remote_path": entry["path"],
            "expected_bytes": entry["bytes"], "actual_bytes": size,
            "expected_sha256": entry["sha256"], "actual_sha256": sha,
            "matches": size == entry["bytes"] and sha == entry["sha256"].lower()
        })

manifest = json.loads(checked(REFS / "c134" / "MANIFEST.json").read_text(encoding="utf-8-sig"))
lookup = {entry["logical_path"]: entry for entry in manifest["files"]}
manifest_checks = []
for rec in records:
    name = rec["local"].removeprefix("data/c135.refs/c134/")
    if not rec["local"].startswith("data/c135.refs/c134/") or name == "MANIFEST.json":
        continue
    logical = "math/" + name
    entry = lookup.get(logical)
    manifest_checks.append({
        "logical_path": logical, "found": entry is not None,
        "matches": bool(entry and entry["sha256"].lower() == rec["actual_sha256"]
                        and entry["remote_commit"] == rec["commit"]
                        and entry["remote_path"] == rec["remote_path"]),
        "manifest_remote_commit": entry.get("remote_commit") if entry else None,
        "manifest_remote_path": entry.get("remote_path") if entry else None
    })

ready = json.loads(checked(OUT / "REVIEW_READY.json").read_text(encoding="utf-8-sig"))
packet_checks = []
for entry in ready["files"]:
    size, sha = digest(ROOT / entry["path"])
    packet_checks.append({"path": entry["path"], "actual_bytes": size,
                          "actual_sha256": sha,
                          "unchanged": size == entry["bytes"] and sha == entry["sha256"]})

contract = json.loads(checked(REFS / "RUN_CONTRACT.json").read_text(encoding="utf-8-sig"))
_, task_sha = digest(ROOT / "data" / "c135.md")
report = {"at_utc": datetime.now(timezone.utc).isoformat(),
          "scope": "Local byte comparison against supplied bindings; no live remote authentication and no mathematical verification.",
          "source_files": records, "c134_manifest_checks": manifest_checks,
          "packet001_checks": packet_checks,
          "fixed_task_sha256": task_sha,
          "fixed_task_matches_contract": task_sha == contract["task_sha256"],
          "all_checks_pass": all(r["matches"] for r in records)
                             and all(r["matches"] for r in manifest_checks)
                             and all(r["unchanged"] for r in packet_checks)
                             and task_sha == contract["task_sha256"]}
checked(OUT / "SOURCE_READBACK.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

checksum_lines = []
for path in sorted(OUT.rglob("*")):
    if path.is_file() and path.name != "CHECKSUMS.sha256":
        _, sha = digest(path)
        checksum_lines.append(sha + "  " + path.relative_to(ROOT).as_posix())
checked(OUT / "CHECKSUMS.sha256").write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")
print(json.dumps({"source_count": len(records), "c134_manifest_count": len(manifest_checks),
                  "packet001_unchanged": all(r["unchanged"] for r in packet_checks),
                  "all_checks_pass": report["all_checks_pass"], "artifact_count": len(checksum_lines)}))
if not report["all_checks_pass"]:
    raise SystemExit(1)
