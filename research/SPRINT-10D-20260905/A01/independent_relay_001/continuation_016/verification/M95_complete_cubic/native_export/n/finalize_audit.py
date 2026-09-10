"""Assemble this completed audit's records and verify its immutable artifact manifest.
Uses only standard-library Python and only this verifier run's files.
This utility aggregates audit records; it does not split or verify mathematical proofs.
"""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone
import re

RUN = "20260910T124101Z_41af890810ad"
BASE = Path(__file__).resolve().parent
WORKSPACE = BASE.parents[1]
MEMORY = WORKSPACE / "memory" / RUN
assert BASE.name == RUN and WORKSPACE.name == "verification"

def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

def read_channel(name):
    path = MEMORY / (name + ".jsonl")
    if not path.exists():
        return []
    entries = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [entry.get("record", entry) for entry in entries]

statement_checks = read_channel("statement_checks")
reference_checks = read_channel("reference_checks")
events = read_channel("events")
failed_checks = read_channel("failed_checks")
for name, records in (("statement_checks", statement_checks), ("reference_checks", reference_checks),
                      ("events", events), ("failed_checks", failed_checks)):
    write_json(BASE / (name + ".json"), records)

helpers = [json.loads((BASE / folder / "findings.json").read_text(encoding="utf-8"))
           for folder in ("certificate_audit", "geometry_audit")]
issues = []
for record in statement_checks + reference_checks:
    issues.extend(record.get("critical_errors", []))
    issues.extend(record.get("gaps", []))
    if record.get("critical_error"):
        issues.append(record["critical_error"])
for helper in helpers:
    report = helper.get("verification_report", helper)
    issues.extend(report.get("critical_errors", []))
    issues.extend(report.get("gaps", []))
    for record in helper.get("statement_checks", []):
        issues.extend(record.get("critical_errors", []))
        issues.extend(record.get("gaps", []))
assert not issues and not failed_checks, issues or failed_checks

payload = json.loads((BASE / "verification.json").read_text(encoding="utf-8"))
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
assert payload["verdict"] == "correct" and payload["repair_hints"] == ""
assert payload["verification_report"]["critical_errors"] == []
assert payload["verification_report"]["gaps"] == []

intro = [
    "# M95 sequential independent audit",
    "",
    "RH_MODE=AUDIT_RH. Requested mathematical roles: gpt-6-astra / ultra.",
    "Effective backend identity: UNVERIFIED. Visibility: submitted current packet, local instructions, primary background sources, and new verifier evidence only.",
    "",
    "All ten scoped claims and their supplied current and historical mathematical proofs were checked. No previous verifier verdict or finite diagnostic was used as a premise. The generic inverse and actual M13 construction were audited internally; the whole package was not weakened to a conditional claim.",
    "",
    "All interim finite-premise checks are discharged by the later fresh reproduction and final dependency-adjudication records.",
    "",
]
for index, record in enumerate(statement_checks, 1):
    intro += ["## " + str(index) + ". " + record.get("location", "Audit record"), "",
              "Status: " + record.get("status", "recorded") + ".", ""]
    for step in record.get("steps", record.get("hypotheses", [])):
        intro.append("- " + step)
    for key in ("summary", "conclusion", "unused_original_hypotheses", "no_global_promotion"):
        if record.get(key):
            intro += ["", record[key]]
    intro += ["", "Critical errors: none. Gaps: none.", ""]
intro += [
    "## External references",
    "",
    "The arXiv theorem index was queried first for the full cited Ikehata statement and returned unrelated theorems. Built-in web fallback located the original theorem, its introductory obstacle assumptions and its supersolution proof. Closure containment and strict positivity are essential; the theorem is background and is not applied to the unrestricted original class. [Ikehata, Theorem 1.2 and Section 2](https://arxiv.org/html/1912.05139v1).",
    "",
    "The special-function normalizations agree with the primary background pages; the finite formula, derivative recurrences and all bounds used here were independently derived locally. The no-Condon R convention is not conflated with Ferrers conventions. [DLMF 10.49](https://dlmf.nist.gov/10.49), [10.51](https://dlmf.nist.gov/10.51), [14.10](https://dlmf.nist.gov/14.10), [10.19](https://dlmf.nist.gov/10.19).",
    "",
    "## Scope and first open arrow",
    "",
    "No unsupported or false line was found in the asserted scoped proof. The one first open arrow beyond it is: the actual source f_r=24 Im J1-Im(Q4)_1 on the fixed I3 path satisfies QTAIL4.",
    "",
    "Actual QTAIL/QTAIL4 is neither proved nor refuted. A merely rapid fourth exterior trace need not extend inward. Higher compatibility, nonlinear integration and continuation to distinct admissible coefficient-one physical endpoint obstacles remain outside the result.",
    "",
    "The archived helper saved-before-reference assertion is contradicted by the submitted order receipt and explicitly corrected by the submitted erratum. This audit retains the correction, does not mark that stronger gate passed, and does not infer a mathematical failure from it. The 46/48 original manifest qualification and transport-before-math rejection are preserved. No private author log or authenticated backend identity is claimed reconstructed.",
    "",
    "## Reproduction",
    "",
    "The unchanged 8671-byte certificate program and four raw execution logs are under certificate_audit/root. Use the installed Python interpreter with certificate_audit/reproduce.py to reproduce all four exact comparisons. Preserve prior rerun outputs before executing again. The detailed source audit, exact values, metadata and historical comparison are in certificate_audit/REPORT.md and comparison_receipt.json.",
    "",
    "The independent 16-item geometry reconstruction is in geometry_audit/REPORT.md. All audit deductions are also recorded in statement_checks.json and reference_checks.json. Computational diagnostics were scoped as nonpremises and were not rerun.",
    "",
    "Terminal verdict: CHECKPOINT. This is the retained original-problem/selected-route state; the scoped proof-verification verdict in verification.json is correct.",
]
(BASE / "SEQUENTIAL_AUDIT.md").write_text("\n".join(intro) + "\n", encoding="utf-8", newline="\n")

# Input receipt binds the exact local submitted prompt; statement extraction is only an input binding.
prompt_bytes = (BASE / "prompt.md").read_bytes()
prompt = prompt_bytes.decode("utf-8")
statement = prompt.split(". Statement: ", 1)[1].split("\n. Proof:", 1)[0]
(BASE / "INPUT_STATEMENT.md").write_text(statement + "\n", encoding="utf-8", newline="")
write_json(BASE / "INPUT_RECEIPT.json", {
    "run_id": RUN, "submitted_prompt_sha256": hashlib.sha256(prompt_bytes).hexdigest(),
    "submitted_prompt_bytes": len(prompt_bytes),
    "input_shape": "proof_markdown_text",
    "source": "This run's prompt.md only; no earlier verifier run read.",
    "statement_binding": "Complete statement segment preceding . Proof:; no proof segmentation utility used.",
    "transport": "Compact JSON parsed values and original-source hashes are distinct; current executable source hash freshly verified."
})

# Diagnostic attachment: scope inspection only, without executing its numerical solver.
marker = "# Complete accompanying file: 08_quadratic_diagnostics.json"
segment = prompt.split(marker, 1)[1].split("\x60\x60\x60text", 1)[1].split("\x60\x60\x60", 1)[0]
diagnostic = json.loads(segment.strip())
write_json(BASE / "DIAGNOSTIC_SCOPE.json", {
    "scope": "Supplied complete diagnostic JSON parsed for nonpremise labels only; no solver rerun or infinite-tail inference.",
    "container_type": type(diagnostic).__name__,
    "runs": [{"N": row.get("N"), "status": row.get("status"), "limitations": row.get("limitations", [])}
             for row in diagnostic],
    "used_as_mathematical_premise": False,
})

receipt = json.loads((BASE / "certificate_audit" / "comparison_receipt.json").read_text(encoding="utf-8"))
assert len(receipt["comparisons"]) == 4
assert all(row["all_parsed_values_identical"] and row["sharp_strict_comparison"]
           and row["tail_exact_rational_strict_comparison"] for row in receipt["comparisons"])
assert all(row["returncode"] == 0 for row in receipt["runs"])
write_json(BASE / "AUDIT_COMPLETION.json", {
    "run_id": RUN, "completed_at_utc": datetime.now(timezone.utc).isoformat(),
    "statement_records": len(statement_checks), "reference_records": len(reference_checks),
    "critical_errors": 0, "gaps": 0, "failed_checks": 0,
    "exact_certificate_leaf_values": sum(row["leaf_values_compared"] for row in receipt["comparisons"]),
    "all_four_certificates_reproduced_and_compared": True,
    "final_verification_file_parsed_and_contract_checked": True,
    "original_problem_resolved": False, "effective_backend_identity": "UNVERIFIED",
})

# Bind immutable audit artifacts. The actively written native log and this manifest itself are excluded.
manifest = BASE / "CHECKSUMS.sha256"
entries = []
for path in sorted(BASE.rglob("*")):
    if not path.is_file() or path == manifest or path == BASE / "log.md":
        continue
    if "__pycache__" in path.parts:
        continue
    entries.append((hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(BASE).as_posix()))
manifest.write_text("".join(digest + "  " + name + "\n" for digest, name in entries),
                    encoding="utf-8", newline="\n")
for digest, name in entries:
    assert hashlib.sha256((BASE / name).read_bytes()).hexdigest() == digest, name
print(json.dumps({"run_id": RUN, "verification_sha256": hashlib.sha256((BASE / "verification.json").read_bytes()).hexdigest(),
                  "immutable_files_checked": len(entries), "statement_records": len(statement_checks),
                  "reference_records": len(reference_checks), "critical_errors": 0, "gaps": 0,
                  "diagnostic_runs": len(diagnostic)}, indent=2))
