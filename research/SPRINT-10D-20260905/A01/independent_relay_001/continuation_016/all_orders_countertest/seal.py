"""Private one-shot byte seal. No mathematical computation or acceptance."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

root = Path(__file__).resolve().parent
relay = root.parent.parent
expected_name = "c016_all_orders_countertest_001"
if root.name != expected_name or root.parent.name != ".runtime":
    raise SystemExit("unexpected private destination")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)
    if path.read_bytes() != data:
        raise RuntimeError("byte readback differs: " + str(path))

def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

pins = {
    "EXPLORATION_DRAFT.md": "4587d89704b8ee4e1779053833da4810618838fad1e23c3a9fe106fa5374fb07",
    "STATEMENT.md": "f44e34a735c8d69300807b977cd3c11d655952db4da643be3775ffa569e1d621",
    "PROOF.md": "66bdaae7a875257a69ee860929271c6bb0d9ac0e28ef807f7a9b8abe6cc45309",
}
for name, expected in pins.items():
    data = (root / name).read_bytes()
    data.decode("utf-8", errors="strict")
    if sha(data) != expected:
        raise RuntimeError("pinned author bytes differ: " + name)

source = relay / ".runtime/c016_actual_endpoint_attack_001/comparison/NEGATIVE_AXIS_COUNTERTEST.md"
source_data = source.read_bytes()
expected_source = "b4bee4137b755ec7b3844f6dee163b44bd5a4c0f6385f8e858699a0d4cb43266"
if len(source_data) != 8429 or sha(source_data) != expected_source:
    raise RuntimeError("prior source byte mismatch")
source_data.decode("utf-8", errors="strict")
snapshot = root / "source_refs/previous_countertest.md"
write_new(snapshot, source_data)
if source.read_bytes() != source_data:
    raise RuntimeError("prior source changed during snapshot")
binding = {
    "format": "c016-private-author-source-binding-v1",
    "source_absolute": str(source),
    "source_relative_to_relay": source.relative_to(relay).as_posix(),
    "snapshot_relative_to_package": snapshot.relative_to(root).as_posix(),
    "bytes": len(source_data), "sha256": sha(source_data), "byte_exact": True,
    "reading_scope": "entire prior author text read in tool 3eb142; required mathematics reproved in current PROOF.md",
    "not_a_new_verifier_verdict": True,
}
write_new(root / "SOURCE_BINDINGS.json", encode(binding))

def record(path):
    data = path.read_bytes()
    data.decode("utf-8", errors="strict")
    return {"path": path.relative_to(root).as_posix(), "bytes": len(data), "sha256": sha(data)}

before = [record(p) for p in sorted(root.rglob("*")) if p.is_file()]
receipt = {
    "format": "c016-all-orders-byte-readback-v1",
    "observed_utc": datetime.now(timezone.utc).isoformat(),
    "status": "AUTHOR_NOT_FRESH_VERIFIED",
    "scope": "mechanical UTF-8/hash/readback only; no mathematical execution or independent verdict",
    "pinned_author_files_unchanged": pins,
    "prior_source_snapshot_byte_exact": True,
    "files_read_back_before_receipt": before,
    "new_native_or_model_calls": False,
    "live_native_outputs_read": False,
    "old_files_modified": False,
}
write_new(root / "BYTE_RECEIPT.json", encode(receipt))
records = [record(p) for p in sorted(root.rglob("*")) if p.is_file()]
manifest = {
    "format": "c016-all-orders-author-package-v1",
    "status": "AUTHOR_NOT_FRESH_VERIFIED",
    "scope": "final full analytic counterexample and distinct retained exploration",
    "files": records,
    "excluded_control_files": ["MANIFEST.json", "CHECKSUMS.sha256"],
}
write_new(root / "MANIFEST.json", encode(manifest))
checksum_records = records + [record(root / "MANIFEST.json")]
checksum_data = "".join(row["sha256"] + "  " + row["path"] + "\n" for row in checksum_records).encode("utf-8")
write_new(root / "CHECKSUMS.sha256", checksum_data)
for row in checksum_records:
    data = (root / row["path"]).read_bytes()
    if len(data) != row["bytes"] or sha(data) != row["sha256"]:
        raise RuntimeError("final readback differs: " + row["path"])
print(json.dumps({
    "scope": "byte seal only", "exit_condition": "all exact readbacks matched",
    "package": str(root), "manifest_rows": len(records),
    "total_files": len(checksum_records) + 1,
    "manifest_sha256": sha((root / "MANIFEST.json").read_bytes()),
    "checksums_sha256": sha(checksum_data),
    "proof_sha256": pins["PROOF.md"],
    "statement_sha256": pins["STATEMENT.md"],
}, ensure_ascii=False, indent=2))
