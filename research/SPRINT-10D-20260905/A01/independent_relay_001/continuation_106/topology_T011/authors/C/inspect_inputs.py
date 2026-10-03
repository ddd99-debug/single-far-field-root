"""Read-only input binding; writes only this author directory. No math replay."""
from pathlib import Path
from hashlib import sha256
import json
from datetime import datetime, timezone

ROOT = Path.cwd().resolve()
OUT = ROOT / "results/c018_topology/T011/authors/C"
assert Path(__file__).resolve().parent == OUT.resolve()

def read_inside(rel):
    path = (ROOT / rel).resolve()
    assert path.is_relative_to(ROOT)
    return path.read_bytes()

def digest(data):
    return sha256(data).hexdigest()

manifest_bytes = read_inside("INPUT_MANIFEST_C106.json")
manifest = json.loads(manifest_bytes)
bound = []
for entry in manifest["entries"]:
    raw = read_inside(entry["staged_path"])
    bound.append({**entry, "actual_bytes": len(raw), "actual_sha256": digest(raw),
                  "verified": len(raw) == entry["bytes"] and digest(raw) == entry["sha256"]})

base = "inputs/c106/continuation_105/"
full = read_inside(base + "PROOF.md")
packet = read_inside(base + "topology_T010/packet03/PROOF.md")
deps = read_inside(base + "topology_T010/packet03/DEPENDENCIES.md")
stmt = read_inside(base + "STATEMENT.md")
pstmt = read_inside(base + "topology_T010/packet03/STATEMENT.md")
binding = {
    "full_proof_sha256": digest(full), "full_proof_bytes": len(full),
    "packet_proof_sha256": digest(packet), "dependencies_sha256": digest(deps),
    "statement_sha256": digest(stmt), "statement_identical_packet03": stmt == pstmt,
    "packet03_exact_prefix": full.startswith(packet),
    "dependencies_exact_suffix": full.endswith(deps),
    "intervening_bytes_repr": repr(full[len(packet):len(full)-len(deps)]),
    "full_proof_equals_service_proof": full == read_inside(base + "topology_T010/verification01/PROOF_WITH_DEPENDENCIES.md"),
}
report = {
    "role": "C", "utc": datetime.now(timezone.utc).isoformat(),
    "purpose": "Read-only byte identity, not mathematical verification or certificate replay",
    "manifest_sha256": digest(manifest_bytes), "manifest_other_fields": {k:v for k,v in manifest.items() if k != "entries"},
    "entries": bound, "C105_composition": binding,
    "all_manifest_entries_verified": all(e["verified"] for e in bound),
}
(OUT / "INPUT_IDENTITY_001.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"entry_count":len(bound), "all_verified":report["all_manifest_entries_verified"], "C105_composition":binding}, indent=2))
assert report["all_manifest_entries_verified"]
assert binding["statement_identical_packet03"] and binding["packet03_exact_prefix"]
assert binding["dependencies_exact_suffix"] and binding["full_proof_equals_service_proof"]
