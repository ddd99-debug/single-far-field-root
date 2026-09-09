"""Assemble verifier evidence from persisted checks; no mathematical computation."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
RUN_ID = BASE.name
WORKSPACE = BASE.parent.parent
MEMORY = WORKSPACE / "memory" / RUN_ID
SOURCE = WORKSPACE.parent / "c013_quadratic_vertical_exploration"


def write_new(name: str, text: str) -> None:
    path = BASE / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def records(channel: str) -> list[dict]:
    return [json.loads(line) for line in (MEMORY / f"{channel}.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    payload = json.loads((BASE / "verification.json").read_text(encoding="utf-8"))
    statements = records("statement_checks")
    references = records("reference_checks")
    failed = records("failed_checks")
    all_findings = [entry["record"] for entry in statements + references]
    critical = [issue for finding in all_findings for issue in finding.get("critical_errors", [])]
    gaps = [issue for finding in all_findings for issue in finding.get("gaps", [])]
    assert payload["verification_report"]["critical_errors"] == critical == []
    assert payload["verification_report"]["gaps"] == gaps == []
    assert payload["verdict"] == "correct" and payload["repair_hints"] == ""
    assert failed == []
    assert len(statements) == 10 and len(references) == 1

    events = records("events")
    freeze = next(entry["record"] for entry in events if entry.get("record", {}).get("event") == "frozen_source_readonly_check")
    raw = freeze["result"]
    integrity = json.loads(raw["output"])
    assert raw["exit_code"] == 0 and integrity["manifest_rows"] == 5
    assert integrity["status"] == "PASS"

    for channel in ("statement_checks", "reference_checks", "failed_checks", "events", "verification_reports"):
        content = (MEMORY / f"{channel}.jsonl").read_text(encoding="utf-8")
        write_new(f"logs/{channel}.jsonl", content)
    write_new("logs/freeze_check.stdout.json", raw["output"])
    write_new("logs/freeze_check.execution.json", json.dumps({k: v for k, v in raw.items() if k != "output"} | {"command": freeze["command"], "scope": "Byte integrity only; no mathematical numerical computation."}, indent=2) + "\n")
    (BASE / "logs" / "freeze_packet.py").write_bytes((SOURCE / "freeze_packet.py").read_bytes())

    delta = {
        "run_id": RUN_ID,
        "RH_MODE": "AUDIT_RH",
        "history_visibility": "Supplied M83 packet, named frozen M83 source and this isolated verifier run only; previous verdicts are not premises.",
        "terminal_verdict": "PROVED",
        "native_verdict": "correct",
        "scope": "Exact frozen M83 T1 and T2, including annihilator versus set-support distinction.",
        "evidence": ["verification.json", "RESULT.md", "DEPENDENCY_GRAPH.mmd", "logs/statement_checks.jsonl", "logs/reference_checks.jsonl"],
        "source_manifest_sha256": integrity["manifest_sha256"],
        "critical_errors": [],
        "gaps": [],
        "first_unproved_or_false_line_in_candidate": None,
        "canonical_control_changes": [],
        "root_acceptance_or_promotion_performed": False,
        "original_problem_status": "unresolved",
        "first_open_arrow_outside_scope": "Derive the required global entire Helmholtz field with partial_e^3 W=0 from a physical exterior total field under the original hypotheses.",
        "formalization_performed": False,
        "mathematical_numerical_computation_performed": False,
        "done_when": "Read the complete supplied packet, verify every proof section sequentially, record every finding, and successfully validate and write the native verification.json.",
        "done_when_met": True,
    }
    write_new("STATE_DELTA.json", json.dumps(delta, ensure_ascii=False, indent=2) + "\n")

    diagram = """flowchart TD
    H["T1 exact global hypotheses and alleged bounded zero wall"] --> S1["Section 1: nonzero phase and trapped global positive component N"]
    S1 --> S2["Section 2: finite maximal positive fibers; v = -u_YY > 0; v_Y = 0"]
    S1 --> S3["Section 3: compact superlevels and truncations; u in H_0^1; energy identity"]
    S2 --> S4["Section 4: fixed-epsilon multiplier and admissible quotient test"]
    S3 --> S4
    S3 --> S5["Section 5: exact square identity; dominated convergence and Fatou; u = c v"]
    S4 --> S5
    S2 --> S6["Section 6: u_YY = 0 conflicts with -v < 0; T1"]
    S5 --> S6
    G["Arbitrary complex-linear distribution on compact S2"] --> E["Section 7: finite-order entireness and exact differentiation"]
    G --> I["Section 7: compact pushforward; Gaussian Fourier injectivity; sphere extension"]
    E --> EQ["Section 7: derivative vanishing iff t^3 g = 0"]
    I --> EQ
    EQ --> T2["Nonzero annihilated distributions satisfy whole-boundary exclusion; T2"]
    S6 --> T2
    L["Section 8: local t and theta chart"] --> D["h = a delta''' gives t^3 h = -6 a delta, nonzero"]
    L --> S["Division by t^3 off equator gives support implication"]
    D --> SEP["Mere support is weaker than exact annihilation"]
    S --> SEP
    F["Five-row manifest and read-only check"] --> B["Byte integrity evidence only"]
    X["Physical exterior total field"] -. "UNPROVED: entire and directional-polynomial extension" .-> H
"""
    write_new("DEPENDENCY_GRAPH.mmd", diagram)

    report = [
        "# Fresh M83 verification\n",
        f"Run: `{RUN_ID}`. RH_MODE: `AUDIT_RH`.\n",
        "Terminal verdict: **PROVED**, scoped to the exact frozen M83 T1 and T2. Native verification verdict: `correct`. This is an isolated verifier result; no canonical claim promotion or root acceptance was performed.\n",
        "## Theorem statement and hypotheses\n",
        (SOURCE / "STATEMENT.md").read_text(encoding="utf-8"),
        "\n## Verification result\n",
        payload["verification_report"]["summary"] + "\n",
        "Critical errors: none. Gaps: none. First unproved or false line within the candidate: none identified.\n",
        "## Dependencies, proof checks and scope checks in textual order\n",
    ]
    for entry in statements:
        record = entry["record"]
        report.append(f"### {record['location']}\n")
        for index, check in enumerate(record["checks"], 1):
            report.append(f"{index}. {check}\n")
    report.extend([
        "## External references\n",
        references[0]["record"]["reason"] + " No arXiv or web retrieval was performed.\n",
        "## Evidence and scope limitations\n",
        "The actual named frozen source was read without modification. All five file hashes and the complete inventory passed the supplied checker with the installed interpreter. The tool's raw output and exact command are retained in logs. The supplied historical execution identifier is not treated as independently authenticated evidence; this audit records its own execution. The separate supplied m83_attack.md was read in full and is not part of the author's five-row manifest.\n",
        "An additional gpt-6-astra / ultra helper independently checked T2 and Sections 7-8 and reported no error or gap. Its conclusion was supplemental: the main verifier independently reconstructed all eight sections, and no consensus or previous verdict served as a mathematical premise. No third-party theorem was imported, numerical calculation made, formal solver run, or Lean proof claimed.\n",
        "The original full-class fixed-k, fixed-incidence sound-soft inverse-scattering problem remains unresolved. The first open arrow outside this candidate is the passage from a physical exterior total field to a global entire field satisfying the required third directional derivative identity. This audit does not supply that arrow, classify saddle traces, handle all polynomial degrees, exclude all equatorial distributions, or solve strict-cap LG.\n",
        "## Reproducibility\n",
        "Read the exact STATEMENT.md and all eight sections of PROOF.md in the unchanged source directory ../c013_quadratic_vertical_exploration relative to the verification workspace. The source hashes are recorded in logs/freeze_check.stdout.json. Reconstruct the deductions in the ten ordered statement-check records and inspect the single external-reference inventory record. These are analytic verification records, not a numerical proof program.\n",
        "For byte integrity, from the verification workspace run:\n",
        "```powershell\n& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B '../c013_quadratic_vertical_exploration/freeze_packet.py' --check\n```\n",
        "Run the original checker at that source path: the copy in logs is a source archive and has a different directory base. Do not rerun --freeze on the source. The artifact assembler only formats and checks existing verifier records; it performs no mathematical calculation and uses exclusive creation for its report outputs. CHECKSUMS.sha256 covers the stable regular files in this output directory, excluding itself and the runtime-managed live log.md.\n",
    ])
    write_new("RESULT.md", "\n".join(report))

    paths = sorted(path for path in BASE.rglob("*") if path.is_file() and path != BASE / "CHECKSUMS.sha256" and path != BASE / "log.md")
    manifest = "".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(BASE).as_posix()}\n" for path in paths)
    write_new("CHECKSUMS.sha256", manifest)
    print(json.dumps({"status": "written", "run_id": RUN_ID, "native_verdict": payload["verdict"], "output_files_hashed": len(paths), "statement_records": len(statements), "critical_errors": len(critical), "gaps": len(gaps)}, indent=2))


if __name__ == "__main__":
    main()
