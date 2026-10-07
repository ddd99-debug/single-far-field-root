"""Byte-bind the independent review; no mathematical checker or native call."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

out = Path(__file__).resolve().parent
base = out.parent.parent
author = out.parent / "log_radius_inverse_test"
assert out.name == "log_radius_inverse_review"
assert base.name == "independent_relay_001"
assert not (out / "FREEZE_MANIFEST.json").exists(), "Review already frozen"

expected = {
    "PROOF.md": "54b94a2c0bfdd9cf175c0d25c93e8d66a3c692bfd4c92a54a9f8f0e64e6f47f2",
    "FRECHET_INVERSE_COUNTERMODEL.md": "f6555e5edf5b2ddec653419bb7deb3dfc80103dd05f5fc68241c381a18ea6b8c",
    "STATEMENT.md": "43bef61791bf007aa40cd816c24472c63dfaa920d2548fa2e951680aadeb7580",
    "FREEZE_MANIFEST.json": "6817719bd403383c8f7ad12245d05cad2d65c6e68b0bd58cf5943cf70ad6c9fb",
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def put_json(name, data):
    (out / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

snap = out / "snapshots"
snap.mkdir(exist_ok=True)
source_records = []
for name in ["PROOF.md", "FRECHET_INVERSE_COUNTERMODEL.md", "STATEMENT.md", "SOURCE_AND_SCOPE.md", "SOURCE_BINDING.json", "FREEZE_MANIFEST.json"]:
    src = author / name
    data = src.read_bytes()
    if name in expected:
        assert sha(data) == expected[name], name
    dst = snap / ("author_" + name)
    assert not dst.exists()
    dst.write_bytes(data)
    source_records.append({"path": src.relative_to(base).as_posix(), "bytes": len(data), "sha256": sha(data), "role": "complete final source read for this review", "snapshot": dst.relative_to(out).as_posix()})

root_src = out.parent / "ROOT_OUTGOING_SPACE_SCOPE.md"
data = root_src.read_bytes()
dst = snap / "ROOT_OUTGOING_SPACE_SCOPE.md"
assert not dst.exists()
dst.write_bytes(data)
source_records.append({"path": root_src.relative_to(base).as_posix(), "bytes": len(data), "sha256": sha(data), "role": "complete root scope proof read and independently checked", "snapshot": dst.relative_to(out).as_posix()})

deps = json.loads((author / "SOURCE_BINDING.json").read_text(encoding="utf-8"))["sources"]
checked = []
for dep in deps:
    src = base / dep["path"]
    data = src.read_bytes()
    assert len(data) == dep["bytes"], dep["path"]
    assert sha(data) == dep["sha256"], dep["path"]
    checked.append({**dep, "actual_bytes_match": True, "actual_sha256_match": True})

author_manifest = json.loads((author / "FREEZE_MANIFEST.json").read_text(encoding="utf-8"))
for rec in author_manifest["files"]:
    data = (author / rec["path"]).read_bytes()
    assert len(data) == rec["bytes"] and sha(data) == rec["sha256"], rec["path"]

stamp = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
put_json("SOURCE_BINDING.json", {"frozen_at_utc": stamp, "base": "independent_relay_001", "final_sources": source_records, "author_dependency_byte_checks": checked, "read_scope": "The complete final new texts were read. Carrying canonical and interpolation proofs were read in this continuous research task; the audit rederives all new interfaces. Checking all 22 author dependency hashes is a mechanical preservation check, not a claim of a fresh independent mathematical review of every historical text.", "native_verdict_used_as_premise": False})
put_json("MECHANICAL_CHECK.json", {"checked_at_utc": stamp, "source_snapshot_count": len(source_records), "author_dependency_count": len(checked), "author_manifest_entries_checked": len(author_manifest["files"]), "all_requested_hashes_match": True, "all_dependency_bytes_match": True, "all_author_manifest_bytes_match": True, "original_files_modified": False, "numerical_replay": False, "native_request": False, "meaning": "Exact byte/provenance checks only; not a mathematical certification."})

files = []
for p in sorted(out.rglob("*")):
    if p.is_file() and p.name not in {"FREEZE_MANIFEST.json", "CHECKSUMS.sha256"}:
        data = p.read_bytes()
        files.append({"path": p.relative_to(out).as_posix(), "bytes": len(data), "sha256": sha(data)})
put_json("FREEZE_MANIFEST.json", {"kind": "independent complete mathematical audit", "frozen_at_utc": stamp, "reviewer": "azimuthal_audit / Peirce, GPT-6 Astra/ultra", "mathematical_finding": "No material gap found in exact frozen scope; no repair requested", "prior_authorship_disclosed": True, "original_goal_status": "UNRESOLVED", "files": files, "self_hash_excluded": True})
all_files = files + [{"path": "FREEZE_MANIFEST.json", "sha256": sha((out / "FREEZE_MANIFEST.json").read_bytes())}]
(out / "CHECKSUMS.sha256").write_text("".join(f"{r['sha256']}  {r['path']}\n" for r in all_files), encoding="utf-8")
print(json.dumps({"frozen_at_utc": stamp, "files_before_manifest": len(files), "dependency_checks": len(checked), "audit_sha256": sha((out / "AUDIT.md").read_bytes()), "derivations_sha256": sha((out / "INDEPENDENT_DERIVATIONS.md").read_bytes()), "manifest_sha256": sha((out / "FREEZE_MANIFEST.json").read_bytes()), "checksums_sha256": sha((out / "CHECKSUMS.sha256").read_bytes()), "root_scope_sha256": next(r["sha256"] for r in source_records if r["path"].endswith("ROOT_OUTGOING_SPACE_SCOPE.md"))}, indent=2))
