"""Permit exact public proof/provenance artifacts previously omitted by suffix."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os

A = Path(__file__).resolve().parents[1]
P = A / "publication"
target = P / "archive_nonmodel_002.py"
before = target.read_bytes()
text = before.decode("utf8")
needle = "    # Additional C152 execution audit: public dispatch/model metadata only."
assert text.count(needle) == 1
text = text.replace(needle, """    if s == 'review_001/dependency_bodies/provenance_only_04_SRC_080':
        return True
    if name in ('0004_high_frequency_conditional.json',
                '0005_joint_physical_finiteness.json'):
        return True

""" + needle)
target.write_text(text, encoding="utf8", newline="\n")
compile(text, str(target), "exec")
value = {
    "at": datetime.now(timezone.utc).isoformat(),
    "path": str(target),
    "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
    "before_sha256": hashlib.sha256(before).hexdigest(),
    "scope": "Add complete original G003/G004 provenance bytes and two already-read public mathematical progress records; no private transcript export and no change to protected-object guards.",
    "prior_frozen_snapshots_modified": False,
    "model_calls": 0,
}
path = P / "ARCHIVER_IDENTITY_003.json"
temp = path.with_suffix(".json.tmp")
temp.write_text(json.dumps(value, indent=2) + "\n", encoding="utf8")
os.replace(temp, path)
print(json.dumps(value))
