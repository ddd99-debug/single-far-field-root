"""Freeze only this author packet and bind complete carrying sources."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

out = Path(__file__).resolve().parent
base = out.parent.parent
assert out.name == "physical_ray_stokes"
assert out.parent.name == "continuation_009"
assert base.name == "independent_relay_001"
assert not (out / "FREEZE_MANIFEST.json").exists(), "Packet already frozen"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def write_json(name, value):
    (out / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

carry_dir = base / "continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer"
carry = json.loads((carry_dir / "SOURCE_BINDING.json").read_text(encoding="utf-8"))["sources"]
records = []
for r in carry:
    data = (base / r["path"]).read_bytes()
    assert len(data) == r["bytes"], r["path"]
    assert digest(data) == r["sha256"], r["path"]
    records.append({**r, "role": "complete carrying mathematical source or its exact certificate data; no verdict premise", "actual_binding_checked": True})

extra = {
    "continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/ACTUAL_COMPLETED_CONTRAST.md": "2420b9ddd0eca382d0bfd8834ae1916e32c1283bbfc501aecaef9d8491d31245",
    "continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/ANGULAR_SYMBOL_CLOSURE.md": "c0e43b69139da6ffb73a6d94f2abe13ad357ad1b63faeedb471a42b286eb7a3f",
}
for name, expected in extra.items():
    data = (base / name).read_bytes()
    assert digest(data) == expected, name
    records.append({"path": name, "bytes": len(data), "sha256": digest(data), "role": "complete source read in full for this new boundary-ray proof; strict-sector conclusion not extrapolated", "actual_binding_checked": True})

for name in ["continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/SOURCE_BINDING.json", "continuation_009/INITIAL_JUDGMENT.md"]:
    data = (base / name).read_bytes()
    records.append({"path": name, "bytes": len(data), "sha256": digest(data), "role": "source mapping or original task boundary; not a mathematical verdict", "actual_binding_checked": True})

stamp = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
write_json("SOURCE_BINDING.json", {"base": "independent_relay_001", "recorded_at_utc": stamp, "sources": records, "full_proofs_required_for_verification": True, "prior_native_verdict_used_as_premise": False, "carrying_sources_modified": False})
write_json("MECHANICAL_CHECK.json", {"checked_at_utc": stamp, "source_count": len(records), "all_expected_bytes_and_hashes_match": True, "mathematical_or_numerical_replay": False, "native_request": False, "source_mutation": False, "meaning": "Byte-binding only; not acceptance of a mathematical theorem."})
files = []
for p in sorted(out.rglob("*")):
    if p.is_file() and p.name not in {"FREEZE_MANIFEST.json", "CHECKSUMS.sha256"}:
        data = p.read_bytes()
        files.append({"path": p.relative_to(out).as_posix(), "bytes": len(data), "sha256": digest(data)})
write_json("FREEZE_MANIFEST.json", {"kind": "complete author physical-ray Stokes candidate", "frozen_at_utc": stamp, "status": "awaiting independent mathematical review and root-organized fresh verification", "statement": "STATEMENT.md", "complete_proof": "PROOF.md", "files": files, "self_hash_excluded": True, "scope": "full actual canonical central defect on physical imaginary ray, additive completed transfer, explicit subsequence lower bound", "original_goal_status": "UNRESOLVED"})
rows = files + [{"path": "FREEZE_MANIFEST.json", "sha256": digest((out / "FREEZE_MANIFEST.json").read_bytes())}]
(out / "CHECKSUMS.sha256").write_text("".join(f"{r['sha256']}  {r['path']}\n" for r in rows), encoding="utf-8")
print(json.dumps({"frozen_at_utc": stamp, "source_count": len(records), "proof_sha256": digest((out / "PROOF.md").read_bytes()), "proof_bytes": (out / "PROOF.md").stat().st_size, "statement_sha256": digest((out / "STATEMENT.md").read_bytes()), "manifest_sha256": digest((out / "FREEZE_MANIFEST.json").read_bytes()), "checksums_sha256": digest((out / "CHECKSUMS.sha256").read_bytes())}, indent=2))
