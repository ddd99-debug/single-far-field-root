"""Freeze only this private composition review; read all source bytes as-is."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent
SOURCE_ROWS = [
    ("continuation_009/analytic_gauge_precheck/STATEMENT.md", "m58_statement.md", "Complete actual analytic-all-jet statement read"),
    ("continuation_009/analytic_gauge_precheck/PROOF.md", "m58_proof.md", "Complete proof read; common parameter domain, fixed middle band and exact Eulerian jets"),
    ("continuation_010/cauchy_parameter_family/STATEMENT.md", "m59_statement.md", "Complete statement read; conditional application and all-finite-jets condition"),
    ("continuation_010/cauchy_parameter_family/CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md", "m59_proof.md", "Complete proof read; exact pairing, outgoing estimates, entire criterion, parameter and mixed-radius conclusions"),
    ("continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md", "finite_order_proof.md", "Complete proof reread; every initial seed class and fixed-prefix interpolation/induction estimates"),
    ("continuation_009/borel_actual_instance/PROOF.md", "canonical_prefix_proof.md", "Complete proof reread; sections1-2 used, Borel realization not an analytic-family premise"),
    ("continuation_010/research/native/first_pass/global_cauchy_attack.md", "existing_local_plane_obstruction.md", "Complete source read for existing stronger local plane-obstruction scope, not a novelty claim"),
    ("continuation_009/analytic_gauge_precheck/SOURCE_BINDING.json", "m58_source_binding.json", "Dependency metadata read; no verdict premise"),
    ("continuation_010/cauchy_parameter_family/SOURCE_BINDING.json", "m59_source_binding.json", "Dependency metadata read; no verdict premise"),
]

def digest(b):
    return hashlib.sha256(b).hexdigest()

snap = OUT / "inputs"
snap.mkdir(exist_ok=True)
bindings = []
for rel, name, role in SOURCE_ROWS:
    source = RELAY / rel
    data = source.read_bytes()
    data.decode("utf-8-sig")
    dest = snap / name
    if dest.exists():
        assert dest.read_bytes() == data, (rel, "observed source changed")
    else:
        dest.write_bytes(data)
    assert source.read_bytes() == data, (rel, "unstable source read")
    bindings.append({"source": rel, "snapshot": dest.relative_to(OUT).as_posix(), "bytes": len(data), "sha256": digest(data), "stable_read": True, "read_and_use_scope": role})

binding = {
    "utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Bounded mathematical composition check, not a repeat of each full native audit or a new Goal",
    "sources": bindings,
    "native_verdicts_used_as_proof_premises": False,
    "mathematical_numerical_replays": [],
    "actions_not_taken": ["native request", "Git", "publishing", "Goal", "B", "installation", "extra worker"],
    "original_goal_completed": False,
}
(OUT / "INPUT_BINDING.json").write_text(json.dumps(binding, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

files = []
for p in sorted(OUT.rglob("*")):
    if p.is_file() and p.name != "FREEZE_MANIFEST.json":
        data = p.read_bytes()
        data.decode("utf-8-sig")
        files.append({"path": p.relative_to(OUT).as_posix(), "bytes": len(data), "sha256": digest(data)})
manifest = {
    "utc": datetime.now(timezone.utc).isoformat(),
    "status": "Complete independent composition argument; no composition gap found",
    "original_goal_completed": False,
    "self_excluded": "FREEZE_MANIFEST.json",
    "files": files,
}
(OUT / "FREEZE_MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"source_files": len(bindings), "frozen_files": len(files), "composition_sha256": digest((OUT / "COMPOSITION.md").read_bytes()), "binding_sha256": digest((OUT / "INPUT_BINDING.json").read_bytes()), "manifest_sha256": digest((OUT / "FREEZE_MANIFEST.json").read_bytes())}))
