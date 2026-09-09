"""Bind this independent review to exact source bytes; no source or Git mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import difflib

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent
assert OUT.name == "root_incident_topology_review"
assert OUT.parent.name == "continuation_009"

def sha(b):
    return hashlib.sha256(b).hexdigest()

def save(relative, data):
    p = OUT / relative
    assert p.resolve().is_relative_to(OUT)
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        data = data.encode("utf-8")
    p.write_bytes(data)

def jsave(relative, obj):
    save(relative, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

expected = {
    "continuation_009/root_incident_topology/PROOF.md":
        "c27072c68e29a281a5881e31b44d2d19d35db6e209a4c05ad18f1d3294a4078e",
    "continuation_009/root_incident_topology/STATEMENT.md":
        "4fa7530484c66865a1240f5b02594966d1738950419513aec457dd3ba7f06f05",
    "continuation_009/root_incident_topology/EXPLICIT_ESCAPE_EXAMPLE.md":
        "bdc3cd5133f5e7a5168f494cb0a5fab02423761e1b9d14a10ffb0987bf43caed",
    "continuation_008/curved_incident_test/PROOF.md":
        "47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab",
    "continuation_008/curved_incident_test/STATEMENT.md":
        "982211459ab41295e284ff4eecdf28aab3ba2c0407937e895aeb8fcb268ae581",
}
items = [
    (p, "complete final author input; independently read in full")
    for p in expected
]
items.append((
    "continuation_009/root_incident_topology/history/PROOF_before_bump_support_wording.md",
    "preserved preliminary proof, independently read before wording correction",
))
binding_path = "continuation_008/curved_incident_test/SOURCE_BINDING.json"
binding_bytes = (RELAY / binding_path).read_bytes()
binding = json.loads(binding_bytes)
items.append((binding_path, "complete M47 source/dependency map"))
for entry in binding["sources"]:
    p = entry["path"]
    expected[p] = entry["sha256"]
    if p.endswith(".json"):
        role = "whole carrying finite certificate; no new numerical replay in this review"
    elif p.endswith(".py"):
        role = "complete carrying finite certificate program independently read; not rerun"
    elif "ACTUAL_BESSEL_SYMBOLS" in p:
        role = "complete source bound; needed normalized Bessel whole-tail premise independently checked"
    else:
        role = "complete carrying mathematical proof independently read in full"
    items.append((p, role))

assert len({p for p, _ in items}) == len(items)
records = []
for relative, role in items:
    src = RELAY / relative
    data = src.read_bytes()
    data.decode("utf-8-sig")
    digest = sha(data)
    if relative in expected:
        assert digest == expected[relative], (relative, digest, expected[relative])
    snapshot = "input_snapshots/" + relative
    save(snapshot, data)
    assert (OUT / snapshot).read_bytes() == data
    records.append({
        "source_relative_to_relay": relative,
        "source_absolute": str(src),
        "snapshot": snapshot,
        "bytes": len(data),
        "sha256": digest,
        "role": role,
    })

new_path = "continuation_009/root_incident_topology/PROOF.md"
old_path = "continuation_009/root_incident_topology/history/PROOF_before_bump_support_wording.md"
new_text = (RELAY / new_path).read_bytes().decode("utf-8")
old_text = (RELAY / old_path).read_bytes().decode("utf-8")
old_line = "Choose a nonnegative C^infinity bump eta supported in (1/2,2) and strictly positive inside that interval."
new_line = "Choose a nonnegative C^infinity bump eta that is zero outside [1/2,2], strictly positive in (1/2,2), and flat at both endpoints."
assert old_text.count(old_line) == 1
assert old_text.replace(old_line, new_line) == new_text
save("BUMP_WORDING_DIFF.txt", "".join(difflib.unified_diff(
    old_text.splitlines(keepends=True), new_text.splitlines(keepends=True),
    fromfile="preserved preliminary PROOF", tofile="final PROOF",
)))

certificate_path = "continuation_006/shape_incidence_continuation/complex_dipole_certificate.json"
replay_path = "continuation_006/shape_incidence_continuation/CERTIFICATE_REPLAY.certificate.json"
certificate_bytes = (RELAY / certificate_path).read_bytes()
cert = json.loads(certificate_bytes)
assert certificate_bytes == (RELAY / replay_path).read_bytes()
assert cert["precision_bits"] == 768
assert len(cert["blocks"]) == 2
assert all(b["dimension"] == 64 and len(b["inverse_row_sum_enclosures"]) == 64
           for b in cert["blocks"])
assert all(b["inverse_infinity_norm_strict_upper_bound"] == 1000 for b in cert["blocks"])
jsave("CARRYING_CERTIFICATE_RECORD.json", {
    "meaning": "Existing complete carrying numerical record, not a new computation or native result",
    "source": certificate_path,
    "sha256": sha(certificate_bytes),
    "original_and_prior_replay_bytes_equal": True,
    "precision_bits": cert["precision_bits"],
    "parity_blocks": [
        {k: b[k] for k in ("first_index", "last_index", "dimension", "inverse_infinity_norm_strict_upper_bound")}
        for b in cert["blocks"]
    ],
    "all_128_row_enclosures_retained_in_source_snapshot": True,
    "new_numerical_replay": "NOT_RUN",
    "new_native_request": "NOT_RUN",
    "analytic_infinite_tail_premise": "Complete first-order proof Sections 5-7, read and bound separately",
})

jsave("SOURCE_BINDING.json", {
    "contract_revision": "A_INDEPENDENT_RELAY_V1_20260908",
    "device": "A",
    "requested_model": "GPT-6 Astra / ultra",
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "binding_scope": "Exact author input bytes and full carrying sources, not a new native result",
    "sources": records,
    "all_expected_hashes_match": True,
    "all_snapshots_byte_exact": True,
    "only_author_proof_change": "Single bump support wording correction; exact diff retained",
    "actual_M47_v2_non_tempered": "NOT_ASSERTED_BY_THIS_PACKET",
    "original_goal": "UNRESOLVED",
})

# Detect author movement after copying. Any change requires a new review binding.
for row in records:
    data = (RELAY / row["source_relative_to_relay"]).read_bytes()
    assert sha(data) == row["sha256"]

jsave("EXECUTION_RECORD.json", {
    "command": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B -X utf8 freeze_review.py",
    "all_checks_completed": True,
    "checks": [
        "five final input hashes plus complete M47 carrying-source hashes",
        "UTF-8 decoding and byte-exact snapshots",
        "single exact bump wording change only",
        "existing source certificate and prior replay byte equality",
        "both stored 64-row certificate blocks retained without numerical rerun",
        "source unchanged between snapshot and final binding",
    ],
    "new_mathematical_computation": "NOT_RUN; independent derivations are written proofs",
    "native_requests": "NOT_RUN",
    "Lean_build_or_axiom_check": "NOT_RUN",
    "Git_or_publication": "NOT_RUN",
})

manifest_name = "FREEZE_MANIFEST.json"
files = []
for p in sorted(OUT.rglob("*")):
    if p.is_file() and p.name != manifest_name:
        data = p.read_bytes()
        files.append({"path": p.relative_to(OUT).as_posix(), "bytes": len(data), "sha256": sha(data)})
jsave(manifest_name, {
    "kind": "Independent review freeze; manifest excludes itself",
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "count": len(files),
    "files": files,
})
print(json.dumps({
    "status": "COMPLETE_NO_OUTSTANDING_MATHEMATICAL_ERROR_FOUND",
    "sources": len(records),
    "frozen_files_excluding_manifest": len(files),
    "review_sha256": sha((OUT / "REVIEW.md").read_bytes()),
    "independent_derivations_sha256": sha((OUT / "INDEPENDENT_DERIVATIONS.md").read_bytes()),
    "source_binding_sha256": sha((OUT / "SOURCE_BINDING.json").read_bytes()),
    "manifest_sha256": sha((OUT / manifest_name).read_bytes()),
}, indent=2))
