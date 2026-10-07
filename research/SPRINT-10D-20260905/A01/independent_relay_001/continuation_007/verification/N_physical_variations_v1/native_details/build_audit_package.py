"""Package a completed symbolic audit using only the installed standard library.
This script checks artifact integrity, not mathematics, and never splits the proof.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

RUN_ID = "20260908T201202Z_0f08ed0cdc47"
RUN = Path(__file__).resolve().parent
ROOT = RUN.parent.parent
MEMORY = ROOT / "memory" / RUN_ID
PROMPT_HASH = "10a4c2187daa754f13a9cd77a4e88b6a9bd169796343817d7c37d14ec2fc1c36"

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def records(channel):
    path = MEMORY / (channel + ".jsonl")
    return [json.loads(line)["record"] for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

def write_text(name, content):
    path = RUN / name
    assert path.resolve().is_relative_to(RUN)
    path.write_text(content, encoding="utf-8", newline="\n")

def verify():
    report = read_json(RUN / "verification.json")
    assert set(report) == {"verification_report", "verdict", "repair_hints"}
    vr = report["verification_report"]
    assert set(vr) == {"summary", "critical_errors", "gaps"}
    assert isinstance(vr["summary"], str) and vr["summary"]
    assert isinstance(vr["critical_errors"], list) and isinstance(vr["gaps"], list)
    assert report["verdict"] == ("wrong" if vr["critical_errors"] or vr["gaps"] else "correct")
    if report["verdict"] == "correct":
        assert report["repair_hints"] == ""
    else:
        assert isinstance(report["repair_hints"], str) and report["repair_hints"]
    assert sha256(RUN / "prompt.md") == PROMPT_HASH
    count = 0
    for line in (RUN / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        path = (RUN / name).resolve()
        assert path.is_relative_to(ROOT), name
        assert sha256(path) == digest, name
        count += 1
    return count

if "--verify-only" in sys.argv:
    print(json.dumps({"integrity": "ok", "checked_files": verify(), "mathematical_test": False}))
    raise SystemExit(0)

assert RUN.name == RUN_ID and MEMORY.resolve().is_relative_to(ROOT)
assert sha256(RUN / "prompt.md") == PROMPT_HASH
prompt = (RUN / "prompt.md").read_text(encoding="utf-8")
prefix = "Run_id: " + RUN_ID + ". Statement: "
assert prompt.startswith(prefix)
# Copy the target only at the native request's explicit delimiter.
# The entire proof remains untouched in prompt.md.
statement_end = prompt.index("\n. Proof:\n", len(prefix))
statement = prompt[len(prefix):statement_end]
write_text("INPUT_STATEMENT.md", statement + "\n")
meta_path = MEMORY / "meta.json"
meta = read_json(meta_path)
if meta.get("statement") != statement:
    meta["initial_statement_summary"] = meta.get("statement")
meta["statement"] = statement
meta["statement_record"] = "Exact Statement text at native Statement/Proof delimiters; full authoritative request is unchanged in results/" + RUN_ID + "/prompt.md."
meta["native_prompt_sha256"] = PROMPT_HASH
meta["updated_at_utc"] = datetime.now(timezone.utc).isoformat()
meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

checks = records("statement_checks")
references = records("reference_checks")
assert len(checks) == 29
assert all(not r.get("critical_errors") and not r.get("gaps") for r in checks)
completed_refs = [r for r in references if r.get("stage") == "web_fallback_and_context_comparison_completed"]
assert len(completed_refs) == 3
assert all(r.get("web_match_found") and not r.get("critical_errors") and not r.get("gaps") for r in completed_refs)
report = read_json(RUN / "verification.json")
assert report["verdict"] == "correct"
assert not report["verification_report"]["critical_errors"] and not report["verification_report"]["gaps"]

audit_lines = [
    "# Sequential proof audit", "", "Run: " + RUN_ID, "",
    "RH_MODE = AUDIT_RH. Allowed history: submitted Statement/Proof, local verifier contracts/skills, and independent primary sources. Prior outcomes and author histories were excluded.", "",
    "Entries preserve the root verifier's reading order. Each bullet records an independently checked deduction, not an executable mathematical test.", ""
]
for index, item in enumerate(checks, 1):
    audit_lines.extend(["## " + str(index) + ". " + item["location"], "", "Status: checked; no critical errors or gaps.", ""])
    audit_lines.extend("- " + step for step in item.get("checks", []))
    audit_lines.append("")
write_text("SEQUENTIAL_AUDIT.md", "\n".join(audit_lines))

graph = """flowchart TD
    H["Exact target hypotheses"]
    S["Smooth layers, jumps and Fredholm inverse"]
    U["Physical solvability and frequency/incidence analyticity"]
    R["Rellich and connected-exterior continuation"]
    G["Exact Green pairings"]
    M["Plane-specific vector moments"]
    Q["Relative mass identity"]
    T["Stress tensor and separate smooth-domain subtraction"]
    P["Relative dilation pressure"]
    A["Fixed bounded rough region and H_0^1 cutoff"]
    C["Sine-basis cube capacity"]
    J["Real and complex plane-wave jet independence"]
    F["Outgoing frequency cancellation and Hermitian compatibility"]
    B["Finite jet and frequency-direction contact budgets"]
    X["Exact coefficient-one similarity covariance"]
    D["Nonzero dilation derivative and center-uniform norm bounds"]
    O["Rotation-jet separation and local similarity classification"]
    V["Complete scoped variation-constraint theorem"]
    N["Original uniqueness or exact-pair problem remains open"]
    H --> S --> U
    H --> R
    U --> G --> M
    U --> Q
    R --> Q
    H --> T
    R --> T --> P
    R --> A
    U --> A
    H --> C
    U --> J
    A --> F
    U --> F
    A --> B
    C --> B
    J --> B
    U --> X
    F --> D
    X --> D
    U --> D
    B --> O
    X --> O
    M --> V
    P --> V
    Q --> V
    D --> V
    O --> V
    V -. "does not establish" .-> N
"""
write_text("DEPENDENCY_GRAPH.mmd", graph)
first_open_arrow = "Exclude or exactly realize an isolated original physical same-data pair compatible with the proved scale, rotation and boundary-moment constraints."
delta = {
    "run_id": RUN_ID,
    "RH_MODE": "AUDIT_RH",
    "allowed_history_visibility": "Submitted Statement/Proof, local verifier contract/skills, independent primary sources; no prior outcomes or author history.",
    "terminal_verdict": "PROVED",
    "terminal_scope": "Only the supplied conditional original-class physical variation constraints theorem.",
    "verification_verdict": "correct",
    "canonical_edits": [],
    "proposed_global_claim_promotions": [],
    "original_target_status": "unresolved",
    "first_open_arrow": first_open_arrow,
    "native_prompt_sha256": PROMPT_HASH,
    "verification_json_sha256": sha256(RUN / "verification.json"),
    "evidence": ["prompt.md", "INPUT_STATEMENT.md", "verification.json", "SEQUENTIAL_AUDIT.md", "../../memory/" + RUN_ID + "/statement_checks.jsonl", "../../memory/" + RUN_ID + "/reference_checks.jsonl"],
    "formalization_performed": False,
    "numerical_mathematical_claims": [],
    "implementation_note": "Isolated audit outcome only; no workflow, claim ledger, canonical state, branches, or Goal status edited."
}
write_text("STATE_DELTA.json", json.dumps(delta, ensure_ascii=False, indent=2) + "\n")
result = """# Verification result

Terminal verdict: PROVED

Scope: the supplied conditional **Original-class physical variation constraints** theorem only.

Run: """ + RUN_ID + """
RH_MODE = AUDIT_RH
Mathematical-role model policy: gpt-6-astra / ultra.
History visibility: supplied Statement/Proof, local verifier contract/skills, and independent primary sources. Prior author outcomes were not premises.

## Theorem and hypotheses

[INPUT_STATEMENT.md](INPUT_STATEMENT.md) preserves the exact target statement extracted from the native request. [prompt.md](prompt.md) preserves that request and complete proof unchanged.

The proof retains bounded one-sided smooth obstacles, connected exteriors, the coefficient-one incident plane, full zero Dirichlet boundary condition, outgoing radiation and stated far-field normalization. Disconnected obstacles/boundaries and arbitrary contacts, crossings and bounded common-exterior pockets are allowed. Distinctness, cube containment, positive frequency, integer multiplicities, immersion and axis transversality are used where stated.

## Proof evidence and dependency boundary

[verification.json](verification.json) is the validated native output: verdict correct, with both issue lists empty. [SEQUENTIAL_AUDIT.md](SEQUENTIAL_AUDIT.md) records all 29 ordered statement/scope checks with individual deductions. [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) records the carrying chain.

The audit checks Green signs and factors, stress traction and trace, compact relative integrals, rough-region zero traces and distance cutoff, cube projection, real/complex jet independence, the frequency-derivative weak compatibility contradiction, and exact coefficient-one geometric transformations. Center-uniform bounds use exact norm identities.

The three papers were searched with the required arXiv-theorem tool first, then located and checked through primary-source web retrieval. They are contextual references, not missing premises:

- [Martin, Wave Motion 86 (2019)](https://inside.mines.edu/~pamartin/ref-paps/R144_WMw.pdf).
- [Colton and Kress, OWP2017-24](https://publications.mfo.de/bitstream/handle/mfo/1323/OWP2017_24.pdf?isAllowed=y&sequence=1).
- [Kress, ANZIAM J.42 (2000)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D4F49AB00C9D89921CBBE374C67A9AD1/S1446181100011603a.pdf/integral-equation-methods-in-inverse-obstacle-scattering.pdf).

Exact source comparisons and arXiv returns are retained in the run's reference_checks.jsonl; retrieval limitations are in events.jsonl. Two supplementary model-matched auditors checked disjoint portions. The root independently reconstructed the full chain; agreement was not proof evidence.

## Scope limitations and first open arrow

First unsupported line inside the scoped proof: none found.

This result does not prove unrestricted fixed-plane uniqueness, construct a matching pair, assert pair-independent lower coefficients, require extra measurements in the original problem, or promote a global claim.

First open arrow outside this theorem: """ + first_open_arrow + """

No numerical certificate or formal proof is asserted. No runtime, package, library, browser or environment was installed or changed. No other workspace, frozen source, branch, canonical state or Goal was modified.

The native request hash anchors the audited input. Historical source files and ASSEMBLY_AUDIT.json named inside that input were not inspected outside this isolated workspace; this report does not attest to their historical hashes. The native log.md remains untouched and is omitted from checksums because the calling harness may update it later.

## Reproducibility

Read the native prompt in its written order against the detailed audit and linked primary sources. Memory channels are in ../../memory/""" + RUN_ID + """/. CHECKSUMS.sha256 anchors the native input/output, audit artifacts, packaging source and current memory records.

Run the existing interpreter with build_audit_package.py --verify-only from this directory to check the JSON invariants and listed hashes. That checks artifact integrity only; the mathematical audit is symbolic.
"""
write_text("RESULT.md", result)
log = {
    "operation": "audit artifact packaging and integrity verification",
    "run_id": RUN_ID,
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "statement_check_count": len(checks),
    "completed_reference_count": len(completed_refs),
    "native_output_verdict": report["verdict"],
    "critical_error_count": len(report["verification_report"]["critical_errors"]),
    "gap_count": len(report["verification_report"]["gaps"]),
    "native_prompt_sha256": sha256(RUN / "prompt.md"),
    "native_verification_sha256": sha256(RUN / "verification.json"),
    "runtime": sys.executable,
    "mathematical_computation": False,
    "notes": "No mathematical result is inferred from this script. Native JSON is read, never rewritten."
}
write_text("audit_artifacts.log", json.dumps(log, ensure_ascii=False, indent=2) + "\n")
files = [RUN / name for name in [
    "prompt.md", "verification.json", "INPUT_STATEMENT.md", "SEQUENTIAL_AUDIT.md",
    "DEPENDENCY_GRAPH.mmd", "STATE_DELTA.json", "RESULT.md", "build_audit_package.py", "audit_artifacts.log"
]]
files.extend(MEMORY / name for name in [
    "meta.json", "statement_checks.jsonl", "reference_checks.jsonl",
    "verification_reports.jsonl", "failed_checks.jsonl", "events.jsonl"
])
checksum_lines = []
for path in files:
    name = path.relative_to(RUN).as_posix() if path.is_relative_to(RUN) else "../../memory/" + RUN_ID + "/" + path.name
    checksum_lines.append(sha256(path) + "  " + name)
write_text("CHECKSUMS.sha256", "\n".join(checksum_lines) + "\n")
print(json.dumps({"packaged": True, "integrity": "ok", "checked_files": verify(), "mathematical_test": False}))

