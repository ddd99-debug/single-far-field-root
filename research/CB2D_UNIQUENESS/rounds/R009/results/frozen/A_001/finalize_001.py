"""Create-only local provenance/QA artifacts for R009 A.

No Git, network, model, service, native-memory or control-state access.
All explicit file reads and writes are checked to be under the current root.
The script is intended to run once; it refuses to overwrite its outputs.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

root = Path.cwd().resolve()
out = root / "results/R009_A"
ref = "data/cb2d/CB2D-R001-20261016.refs/"


def checked(relative):
    path = (root / relative).resolve()
    path.relative_to(root)
    return path


def read_json(relative):
    return json.loads(checked(relative).read_text(encoding="utf-8-sig"))


def write_new(name, payload):
    path = checked("results/R009_A/" + name)
    text = payload if isinstance(payload, str) else json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


stamp = datetime.now(timezone.utc).isoformat()
old_index = read_json(ref + "BASELINE_INDEX.json")
r008_index = read_json("input/R008_EXACT_INPUTS.json")
expected = {}
for entry in old_index["files"]:
    expected[entry["local_reference"].replace("\\", "/")] = {
        "sha256": entry["sha256"].lower(), "bytes": entry["bytes"],
        "basis": "provided BASELINE_INDEX metadata; not a live Git fetch",
        "reference_commit": entry.get("baseline_commit")}
for entry in r008_index["files"]:
    expected[ref + entry["path"]] = {
        "sha256": entry["sha256"].lower(), "bytes": entry["bytes"],
        "basis": "input/R008_EXACT_INPUTS.json exact R008 binding",
        "reference_commit": entry.get("fixed_commit")}
for entry in read_json("input/MANIFEST.json")["files"]:
    expected["input/" + entry["path"]] = {
        "sha256": entry["sha256"], "bytes": entry["bytes"],
        "basis": "input/MANIFEST.json"}
user_binding = read_json("input/USER_INSTRUCTION_BINDING.json")
expected["input/USER_INSTRUCTION.md"] = {
    "sha256": user_binding["sha256"], "bytes": user_binding["bytes"],
    "basis": "input/USER_INSTRUCTION_BINDING.json"}
binding = read_json("input/PROJECT_BINDING.json")
expected["data/cb2d/CB2D-R001-20261016.md"] = {
    "sha256": binding["problem_sha256"], "basis": "input/PROJECT_BINDING.json"}

# These are retrospective descriptions of ACTUAL visible tool displays.
# No individual read time is fabricated; stamp is the ledger-creation time.
specs = []


def full(path, purpose, evidence):
    specs.append((path, "FULL_TEXT_READ_THIS_CONTEXT", None, purpose, evidence))


def partial(path, ranges, purpose, evidence):
    specs.append((path, "SELECTED_LINES_READ", ranges, purpose, evidence))


def index_only(path, purpose, evidence):
    specs.append((path, "INDEX_OR_METADATA_ONLY_NOT_FULL_PROOF_READ", [], purpose, evidence))


for name in ["USER_INSTRUCTION.md", "TASK.md", "MATH_AND_SOURCES.md", "PROJECT_BINDING.json", "RUN_CLOCK.json", "MEMORY_CONTINUITY_LIMIT.md"]:
    full("input/" + name, "mandatory initial R009 input", ["85fc9c: complete combined display"])
full("data/cb2d/CB2D-R001-20261016.md", "unchanged original problem", ["7e58f4: entire problem at start of oversized later index display; index itself not counted full"])
for name in ["MANIFEST.json", "TASK_VERIFICATION.json", "USER_INSTRUCTION_BINDING.json"]:
    full("input/" + name, "local task/source binding metadata; no live Git claim", ["6a02ea"])
index_only("input/R008_EXACT_INPUTS.json", "programmatic exact-entry lookup and hash binding; oversized human display truncated", ["7e58f4", "a9af3c", "finalize_001.py parses metadata"])
index_only(ref + "BASELINE_INDEX.json", "programmatic old-reference metadata lookup; keys and one sample displayed only", ["6a02ea", "ca1c7e", "finalize_001.py parses metadata"])
for skill in ["obtain-immediate-conclusions", "search-math-results", "construct-counterexamples"]:
    full(".agents/skills/" + skill + "/SKILL.md", "locally applied skill; native writes stopped after rejection", ["6ce0a8"])
for relative in ["R008/REPORT.md", "R008/PROOF_INVENTORY.md", "R007/PROOF_INVENTORY.md"]:
    full(ref + relative, "source/status indexing before targeted proof reading", ["6ce0a8"])
full(ref + "R008/results/frozen/MAIN_001/PERSONAL_DERIVATION_001_v2.md", "exact original-mu and complete-source scope", ["49859c: complete text"])
full(ref + "R008/results/frozen/R1_MU_REVIEW_RESUME_004/FIRST_REPORT_001.md", "accurate R1 first-report scope and reconstructed chain", ["3fdd3c: complete text"])
full(ref + "R008/results/frozen/R2_AUDIT_CLOSE_003/FIRST_REPORT_001.md", "accurate R2 first-report scope and reconstructed chain", ["9d1612: complete text"])
for relative in ["R008/results/frozen/R1_MU_REVIEW_RESUME_004/REVIEW_SCOPE_001.md", "R008/results/frozen/R2_AUDIT_CLOSE_003/REVIEW_SCOPE_001.md"]:
    full(ref + relative, "scope exclusions; no whole M/N2 audit inherited", ["950b57: complete scope files after source display"])
full(ref + "R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md", "complete actual fixed-history collar theorem and full-source boundary", ["1426c3: initial source display through at least line 325", "950b57: lines 326-end repair after oversized combined display"])
full(ref + "R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md", "exact historical nonauthor continuation scope; not a new audit", ["950b57: lines 1-180; a short introductory truncation repaired by 0465ae lines 1-35", "69d5d4: lines 166-215", "ca1c7e: lines 181-end complete repair"])
partial(ref + "R008/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md", [[1, 220]], "historical finite-base and whole-OPEN adoption scopes only", ["49859c: first 220 lines"])
full(ref + "R008/results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json", "final historical mathematical status; no canonical update", ["0465ae: initial JSON display through at least line 218", "69d5d4: lines 219-283 repair", "e2d2b6: lines 261-end"])
full(ref + "R008/results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md", "complete annular source-cut proof, its w-domain restriction, and final reference conversion", ["b1314f: entire body including section 7"])
full(ref + "R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md", "preserve exact historical C audit boundary; nineteen antecedents not reread", ["69d5d4: complete first file"])
full(ref + "R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md", "complete kernel and original product/log conventions", ["69d5d4: source body, small paragraph truncated", "146467: lines 111-end repairs truncated paragraph"])
full(ref + "R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md", "full original sources, fixed endpoint, actual integers and source jumps", ["146467: lines 1-170", "f40e0b: lines 171-end"])
full(ref + "R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md", "exact 2D optical normalization; only displayed derivation used, no Pharos original imported", ["146467: complete body"])
full(ref + "R007/results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md", "exclude rediscovery of prior annihilator/resonant-alignment failure", ["f40e0b: lines 1-157", "e2d2b6: lines 158-428", "d66c45: lines 429-end"])
index_only(ref + "R008/results/frozen/C_001/DIRECT_N2X2_001.md", "heading and pattern search for overlap only; no theorem imported", ["0465ae rg headings/patterns", "69d5d4 rg lifting/resonance patterns"])

records = []
for path, mode, ranges, purpose, evidence in specs:
    physical = checked(path)
    raw = physical.read_bytes()
    digest = sha256(raw).hexdigest()
    lines = len(raw.decode("utf-8-sig").splitlines())
    bound = expected.get(path)
    if bound:
        assert digest == bound["sha256"], (path, "hash mismatch", digest, bound)
        if "bytes" in bound:
            assert len(raw) == bound["bytes"], (path, "byte mismatch")
    if mode == "FULL_TEXT_READ_THIS_CONTEXT":
        ranges = [[1, lines]]
    records.append({"path": path, "sha256": digest, "bytes": len(raw),
                    "lines": lines, "read_mode": mode, "covered_lines": ranges,
                    "purpose": purpose, "visible_display_evidence": evidence,
                    "expected_binding": bound, "binding_matches": True if bound else None,
                    "old_other_context_full_read_reused": False})

write_new("READ_LEDGER_001.json", {
    "created_utc": stamp,
    "role": "A", "activation_id": binding["activation_id"],
    "workspace_root": str(root), "records": records,
    "time_note": "Retrospective ledger from visible actual displays; no per-call timestamps invented.",
    "truncation_note": "Oversized initial tree/index displays are not full reads. Listed proof repairs cover their omitted ranges.",
    "not_claimed_read": ["R005 C entire nineteen-entry dependency chain", "R008 A004 full finite-base author chain", "MAIN005 adjudication after line 220", "full R008 C direct N2/X2 body", "global skills/config outside workspace", "new external paper proofs"],
    "canonical_claim_promotion": False})
write_new("INPUT_INTEGRITY_001.json", {
    "created_utc": stamp, "original_problem_hash_matches": True,
    "checked_entry_count": len(records),
    "bound_entry_count": sum(record["expected_binding"] is not None for record in records),
    "mismatches": [], "r008_baseline": r008_index["baseline"],
    "task_commit_from_provided_binding": binding["fixed_task_commit"],
    "live_github_or_git_check_performed": False,
    "integrity_is_not_mathematical_verification": True})

state = read_json("results/R009_A/STATE_DELTA_001.json")
assert state["terminal_verdict"] == "CHECKPOINT" and state["grade"] == "D"
checks_log = read_json("results/R009_A/MATH_CHECKS_RAW_001.json")
assert all(item["passed"] for item in checks_log["checks"])
required = ["PERSONAL_DERIVATION_001.md", "RESULT_001.md", "READ_LEDGER_001.json",
            "STATE_DELTA_001.json", "DEPENDENCY_GRAPH.mmd", "MATH_CHECKS_RAW_001.json",
            "math_checks_001.py", "NATIVE_INTERFACE_LIMIT_001.json", "WORKLOG_001.md"]
for name in required:
    assert checked("results/R009_A/" + name).is_file(), name
for path in sorted(out.glob("*.json")):
    json.loads(path.read_text(encoding="utf-8-sig"))

write_new("SELF_CHECK_001.md", """# Author self-check 001

This is the same author's review, not an independent nonauthor audit.

- Rechecked material versus annular normals in (3.3), (4.4) and (5.1).
- Rechecked both characteristic logarithms: the interior anti-characteristic endpoint has the same radial half coefficient; its cut winding sign remains explicit.
- Rechecked that the outer ii zero is used only for its source layer, while the actual annular U(y) survives.
- Rechecked the actual fixed-END integer and source-arc conversion signs; no closed root/deck/germ was inferred from a Jordan loop.
- Rechecked the fixed-incidence optical constant 1/(8pi), the four phase matrix entries, and observation -d versus a changed incidence.
- Rechecked that the strict forcing lower bound does not claim a forbidden lifting is supplied by the collar.
- Recomputed the full-kernel substitution: boundary mismatch plus cuts minus endpoint gives exactly conj(F(d)), not zero.
- Kept all resonant directions and all target cases; X2 is not covered by this strictly nested annular calculation.
- The interval diagnostic is explicitly not an original planar scattering pair.
- No T, S or I claim, no independent acceptance, no original-problem blueprint, no verification service or Lean claim.

Exact arithmetic sanity checks passed, with their scope and raw output recorded separately. Local binding/hash checks passed. These checks do not independently certify the mathematical derivations.

The single open arrow remains the original source/global-same-S incompatibility stated in the derivation and RESULT. No new task or next round was started.
""")
write_new("ARTIFACT_QA_001.json", {
    "created_utc": stamp, "required_artifacts_present": True,
    "json_parse_checks": "PASS", "exact_algebra_checks": "PASS_LIMITED_SCOPE",
    "input_hash_checks": "PASS", "native_memory_success": False,
    "independent_review": False, "whole_problem_verified": False,
    "only_new_output_directory": "results/R009_A/",
    "writes_outside_output_directory_by_this_script": False,
    "read_ledger_source_count": len(records),
    "remaining_first_open_arrow": state["first_open_arrow"]})

# Hash all existing new artifacts, including this reproducer, excluding only
# the not-yet-created checksum file itself. No old draft is overwritten.
checksum_lines = []
for path in sorted(out.iterdir(), key=lambda value: value.name):
    if path.is_file() and path.name != "CHECKSUMS.sha256":
        path.resolve().relative_to(out.resolve())
        checksum_lines.append(sha256(path.read_bytes()).hexdigest() + "  " + path.name)
write_new("CHECKSUMS.sha256", "\n".join(checksum_lines) + "\n")
print(json.dumps({"created_utc": stamp, "source_records": len(records),
                  "input_hash_mismatches": 0, "checksummed_artifacts": len(checksum_lines),
                  "terminal_verdict": "CHECKPOINT", "grade": "D",
                  "independent_mathematical_verification": False}, indent=2))
