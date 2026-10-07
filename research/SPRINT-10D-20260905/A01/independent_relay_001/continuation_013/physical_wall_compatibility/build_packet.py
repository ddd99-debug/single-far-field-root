"""Assemble only the new postcomparison packet; never edit retained sources."""
from pathlib import Path
import hashlib
import json

root = Path.cwd().resolve()
pid = "relay001/continuation_013_postcomparison"
out = root / "results" / pid
log = root / "logs" / pid
out.mkdir(parents=True, exist_ok=True)
log.mkdir(parents=True, exist_ok=True)

def read(path):
    return path.read_text(encoding="utf-8-sig")

statement = read(out / "STATEMENT.md")
core = read(out / "CORE_PROOF.md")
helper = read(out / "shape_compatibility" / "STATEMENT_AND_PROOF.md")
proof = (core + "\n\n# Complete supporting real-shape and range derivation\n\n"
         + helper + "\n\n# theorem thm:scoped_postcomparison_results\n\n## statement\n\n"
         + statement + "\n## proof\n\n"
         + "Items 1–4 follow from the rotational filter, near-ball stability, "
         "annulus/solid-torus crossing and moment lemmas above. Items 5–7 "
         "follow from the complete supporting derivation, Sections 1–5. "
         "Item 8 is the exact added-obstacle bridge. All hypotheses are "
         "retained in their statements. This proves the scoped implications "
         "and auxiliary countertests, without establishing the physical "
         "existence premise of item 8. No original alternative is concluded.\n")
(out / "PROOF.md").write_text(proof, encoding="utf-8")

current = read(root / "data" / (pid + ".md"))
start = current.index("# A fixed-incidence inverse obstacle problem")
end = current.index("## Independent research protocol", start)
original = current[start:end].rstrip()
blueprint = ("# Unverified original-target research blueprint\n\n"
             "Terminal lane verdict: CHECKPOINT. This file contains full "
             "scoped reasoning and an explicitly unresolved original theorem. "
             "It is not blueprint_verified.md.\n\n" + proof
             + "\n\n# theorem original_fixed_incidence_target\n\n## statement\n\n"
             + original + "\n\n## proof\n\n"
             + "Not established. The first open arrow is the physical realization "
             "of a complete zero boundary described in FAILURES.md. If a separated "
             "chamber satisfying the connected-exterior condition were realized, "
             "the added-obstacle bridge would give alternative B. The present "
             "interior eigenfunctions and compatibility tests do not supply such "
             "a realization, and do not prove alternative A.\n")
(out / "blueprint.md").write_text(blueprint, encoding="utf-8")
assert blueprint.split("# theorem original_fixed_incidence_target\n\n## statement\n\n")[1].split("\n\n## proof\n\n")[0] == original

# Read-only preservation audit of every declared first-pass byte.
old_manifest = root / "results/relay001/continuation_013/CHECKSUMS.sha256"
rows = []
for line in read(old_manifest).splitlines():
    if not line.strip():
        continue
    digest, rel = line.split("  ", 1)
    source = (root / rel).resolve()
    if not source.is_relative_to(root):
        raise RuntimeError("Old manifest target escapes workspace")
    actual = hashlib.sha256(source.read_bytes()).hexdigest()
    rows.append({"path": rel, "expected": digest, "actual": actual, "match": actual == digest})
preservation = {
    "operation": "read-only SHA256 audit; no old bytes written",
    "old_manifest": str(old_manifest.relative_to(root)).replace("\\", "/"),
    "old_manifest_sha256": hashlib.sha256(old_manifest.read_bytes()).hexdigest(),
    "entries": len(rows), "all_match": all(r["match"] for r in rows), "rows": rows
}
(log / "preservation_check.json").write_text(json.dumps(preservation, indent=2), encoding="utf-8")
if not preservation["all_match"]:
    raise RuntimeError("Earlier frozen-byte mismatch; inspect preservation_check.json")
report = {"normalized_statement": "STATEMENT.md", "normalized_proof": "PROOF.md",
          "original_statement_exact": True, "first_pass_entries": len(rows),
          "first_pass_all_match": preservation["all_match"],
          "native_verifier_called": False, "blueprint_verified_created": False,
          "proof_bytes": (out / "PROOF.md").stat().st_size}
(out / "BUILD_REPORT.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
