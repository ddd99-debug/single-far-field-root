"""Freeze the receipt review only; never modify any native or author source."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

out = Path(__file__).resolve().parent
relay = out.parent.parent
binding = json.loads((out / "RECEIPT_BINDING.json").read_text(encoding="utf-8"))
assert binding["all_checks_true"] and len(binding["checks"]) == 24
for entry in binding["artifacts"]:
    data = (relay / entry["path"]).read_bytes()
    assert len(data) == entry["bytes"]
    assert hashlib.sha256(data).hexdigest() == entry["sha256"], entry["path"]
files = []
for p in sorted(out.rglob("*")):
    if p.is_file() and p.name != "FREEZE_MANIFEST.json":
        data = p.read_bytes()
        files.append({"path": p.relative_to(out).as_posix(), "bytes": len(data),
                      "sha256": hashlib.sha256(data).hexdigest()})
manifest = {"kind": "M51 independent receipt review; manifest excludes itself",
            "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
            "source_bytes_unchanged_since_receipt_check": True,
            "count": len(files), "files": files}
(out / "FREEZE_MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "FROZEN", "files": len(files),
    "review_sha256": hashlib.sha256((out / "RECEIPT_REVIEW.md").read_bytes()).hexdigest(),
    "binding_sha256": hashlib.sha256((out / "RECEIPT_BINDING.json").read_bytes()).hexdigest(),
    "manifest_sha256": hashlib.sha256((out / "FREEZE_MANIFEST.json").read_bytes()).hexdigest()}, indent=2))
