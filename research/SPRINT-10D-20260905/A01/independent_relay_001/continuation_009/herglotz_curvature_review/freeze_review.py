"""Mechanical source binding for the independent Herglotz interface review."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

out = Path(__file__).resolve().parent
base = out.parent.parent
author = out.parent / "herglotz_curvature"
assert out.name == "herglotz_curvature_review" and out.parent.name == "continuation_009"
assert base.name == "independent_relay_001"
assert not (out / "FREEZE_MANIFEST.json").exists(), "Already frozen"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def put(name, obj):
    (out / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

expected = {
    "PROOF.md": "e74c5bcc1f6e8a10fe98d5e7a9b93ec59ea94826642cb3ac179b3b7a443291ab",
    "ACTUAL_HERGLOTZ_OBSTRUCTION.md": "16a6b857ed79b0e7587474d9a089a650a5ae085c6b17848eddbb186dfce57c1a",
    "STATEMENT.md": "46d6bfed5de16286d0971f30ddbd21c867d20a63ba2ac3e987b305f96a7e4e88",
    "FREEZE_MANIFEST.json": "f021c3624d20ac2a41be92d98c5b9005a70e5ef194ae364feb0656131fe4586b",
}
snap = out / "snapshots"
snap.mkdir(exist_ok=True)
records = []
for name in [*expected, "SOURCE_BINDING.json"]:
    data = (author / name).read_bytes()
    if name in expected:
        assert sha(data) == expected[name], name
    dst = snap / name
    assert not dst.exists()
    dst.write_bytes(data)
    records.append({"path": (author / name).relative_to(base).as_posix(), "bytes": len(data), "sha256": sha(data), "snapshot": dst.relative_to(out).as_posix(), "role": "complete final author text or exact source/freeze record"})

deps = json.loads((author / "SOURCE_BINDING.json").read_text(encoding="utf-8"))["sources"]
checked = []
for rec in deps:
    data = (base / rec["path"]).read_bytes()
    assert len(data) == rec["bytes"] and sha(data) == rec["sha256"], rec["path"]
    checked.append({**rec, "actual_bytes_match": True})

extra = base / "continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/all_first_order_corollary/PROOF.md"
data = extra.read_bytes()
records.append({"path": extra.relative_to(base).as_posix(), "bytes": len(data), "sha256": sha(data), "role": "complete earlier all-first-velocity physical corollary reread for this review; no verdict premise"})
manifest = json.loads((author / "FREEZE_MANIFEST.json").read_text(encoding="utf-8"))
for rec in manifest["files"]:
    data = (author / rec["path"]).read_bytes()
    assert len(data) == rec["bytes"] and sha(data) == rec["sha256"], rec["path"]

stamp = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
put("SOURCE_BINDING.json", {"frozen_at_utc": stamp, "base": "independent_relay_001", "direct_sources": records, "author_dependency_byte_checks": checked, "read_scope": "Entire final new mapping, actual corollary and statement; full homogeneous and earlier physical corollary reread. Prior complete carrying proofs read or authored in this continuous task. Checking 22 hashes is preservation evidence, not a fresh mathematical replay of all old files.", "prior_authorship_disclosed": "Reviewer authored physical_ray_stokes/PROOF.md and earlier first-order/Bessel/collar material; this review is independent of the new mapping and assembly, not of its own Stokes dependency.", "native_verdict_premise": False})
put("MECHANICAL_CHECK.json", {"checked_at_utc": stamp, "author_final_hashes_match": True, "source_snapshots": 5, "author_dependency_checks": len(checked), "author_manifest_entries_checked": len(manifest["files"]), "all_author_source_bytes_match": True, "original_files_modified": False, "new_numerical_replay": False, "native_request": False, "mathematical_acceptance_implied_by_byte_check": False})
files = []
for p in sorted(out.rglob("*")):
    if p.is_file() and p.name not in {"FREEZE_MANIFEST.json", "CHECKSUMS.sha256"}:
        data = p.read_bytes()
        files.append({"path": p.relative_to(out).as_posix(), "bytes": len(data), "sha256": sha(data)})
put("FREEZE_MANIFEST.json", {"kind": "independent complete Herglotz curvature review", "frozen_at_utc": stamp, "finding": "No remaining material gap; pre-freeze prescribed-load wording clarification implemented", "original_goal_status": "UNRESOLVED", "files": files, "self_hash_excluded": True})
all_files = files + [{"path": "FREEZE_MANIFEST.json", "sha256": sha((out / "FREEZE_MANIFEST.json").read_bytes())}]
(out / "CHECKSUMS.sha256").write_text("".join(f"{r['sha256']}  {r['path']}\n" for r in all_files), encoding="utf-8")
print(json.dumps({"frozen_at_utc": stamp, "source_checks": len(checked), "audit_sha256": sha((out / "AUDIT.md").read_bytes()), "calculations_sha256": sha((out / "INDEPENDENT_CALCULATIONS.md").read_bytes()), "manifest_sha256": sha((out / "FREEZE_MANIFEST.json").read_bytes()), "checksums_sha256": sha((out / "CHECKSUMS.sha256").read_bytes())}, indent=2))
