"""Read/hash-only source audit plus new-directory freeze. No mathematical replay."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent
assert HERE.name == "third_order_attack"
assert HERE.parent.name == "continuation_008"
CURVED = BASE / "continuation_008" / "curved_incident_test"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def record(path, role=None):
    data = path.read_bytes()
    item = {"path": path.relative_to(BASE).as_posix(),
            "bytes": len(data), "sha256": sha(data)}
    if role is not None:
        item["role"] = role
    return item

def write_json(name, obj):
    path = HERE / name
    assert path.resolve().parent == HERE
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")

expected = {
    "PROOF.md": "47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab",
    "STATEMENT.md": "982211459ab41295e284ff4eecdf28aab3ba2c0407937e895aeb8fcb268ae581",
    "FREEZE_MANIFEST.json": "7630e6513b1d3f6231d1fa210012a716cbe8c6b14b8406936112cd58f0e5d4ad",
}
old_binding = json.loads((CURVED / "SOURCE_BINDING.json").read_text(encoding="utf-8"))
sources = []
for old in old_binding["sources"]:
    item = record(BASE / old["path"], "complete inherited quadratic carrying source")
    assert item["bytes"] == old["bytes"], old["path"]
    assert item["sha256"] == old["sha256"], old["path"]
    sources.append(item)
for name, digest in expected.items():
    item = record(CURVED / name,
                  "fixed quadratic mathematical seed" if name.endswith(".md")
                  else "quadratic freeze provenance; not a mathematical premise")
    assert item["sha256"] == digest, name
    sources.append(item)
sources.append(record(CURVED / "SOURCE_BINDING.json",
                      "quadratic complete-source mapping; not a verdict premise"))
assert len({x["path"] for x in sources}) == len(sources)

write_json("SOURCE_BINDING.json", {
    "kind": "complete byte-bound carrying sources; no verdict premise",
    "base": "independent_relay_001",
    "sources": sources,
    "all_nine_inherited_source_hashes_match": True,
    "three_expected_frozen_quadratic_files_match": True,
    "old_sources_modified": False,
    "new_numerical_or_native_run": False,
})
write_json("MECHANICAL_CHECK.json", {
    "kind": "byte audit only; not a mathematical test",
    "source_count": len(sources),
    "inherited_hash_checks": len(old_binding["sources"]),
    "explicit_frozen_quadratic_hash_checks": len(expected),
    "all_checked_hashes_match": True,
    "mathematical_checker_replayed": False,
    "new_numerical_experiment": False,
    "native_verifier_started_by_author": False,
    "writes_restricted_to": HERE.relative_to(BASE).as_posix(),
})
names = [
    "PROOF.md", "FINITE_ORDER_REALIZATION.md", "STATEMENT.md",
    "SOURCE_AND_SCOPE.md", "SOURCE_BINDING.json", "MECHANICAL_CHECK.json",
    "freeze_packet.py",
]
files = []
for name in names:
    item = record(HERE / name)
    item["path"] = name
    files.append(item)
write_json("FREEZE_MANIFEST.json", {
    "kind": "frozen complete third-order and finite-order candidate",
    "mathematical_status": "author proof candidate; no author native submission",
    "canonical_statement": "STATEMENT.md",
    "complete_proofs": ["PROOF.md", "FINITE_ORDER_REALIZATION.md"],
    "frozen_files": files,
    "source_binding": "SOURCE_BINDING.json",
    "manifest_self_hash_excluded": True,
    "scope": "actual finite-order curved-incidence agreement; no N-uniform or endpoint obstacle claim",
})
for item in files:
    if item["path"] in {"PROOF.md", "FINITE_ORDER_REALIZATION.md", "STATEMENT.md"}:
        print(item["path"], item["bytes"], item["sha256"])
manifest = record(HERE / "FREEZE_MANIFEST.json")
print("FREEZE_MANIFEST.json", manifest["bytes"], manifest["sha256"])
print("Complete source records:", len(sources))
print("Source byte checks: OK. No mathematical computation or native run.")

