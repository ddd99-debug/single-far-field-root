"""Package already completed verification records; does not evaluate proof text."""
from pathlib import Path
import hashlib
import json

out = Path(__file__).resolve().parent
run_id = out.name
workspace = out.parent.parent
memory = workspace / "memory" / run_id
channels = ["statement_checks", "reference_checks", "verification_reports", "failed_checks", "events"]
records = {}
snapshot = out / "memory_snapshot"
snapshot.mkdir(exist_ok=True)
for channel in channels:
    source = memory / (channel + ".jsonl")
    data = source.read_bytes()
    (snapshot / source.name).write_bytes(data)
    entries = [json.loads(line) for line in data.decode("utf-8").splitlines() if line.strip()]
    records[channel] = [entry.get("record", entry) for entry in entries]

payload = json.loads((out / "verification.json").read_text(encoding="utf-8"))
issues = []
for channel in ["statement_checks", "reference_checks"]:
    for record in records[channel]:
        issues.extend(record.get("critical_errors", []))
        issues.extend(record.get("gaps", []))
        if record.get("critical_error"):
            issues.append(record["critical_error"])
assert not issues and not records["failed_checks"]
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
assert payload["verdict"] == "correct" and payload["repair_hints"] == ""
assert payload["verification_report"]["critical_errors"] == []
assert payload["verification_report"]["gaps"] == []

parent_records = [r for r in records["statement_checks"] if not r.get("scope")]
def report_order(record):
    location = record["location"]
    if location.startswith("Statement:"): return 0
    if location.startswith("C "): return 1
    if location.startswith("RADIAL_"): return 2
    if location.startswith("FAR_FIELD_"): return 4
    if location.startswith("SOURCE_"): return 5
    return 6
parent_records.sort(key=report_order)

lines = [
    "# Independent verification of the complete complementary R/C/S packet",
    "",
    "Terminal scoped verdict: **PROVED**.",
    "",
    "Run: `" + run_id + "`. RH_MODE = `AUDIT_RH`.",
    "Allowed history: submitted full packet, its current input artifact, installed arithmetic semantics, and independently retrieved primary sources. Mathematical roles inherit the required `gpt-6-astra` / `ultra` policy.",
    "",
    "## Statement, hypotheses and scope",
    "",
    "The exact target and supplied proof are preserved in [prompt.md](prompt.md). This report accepts all three submitted scoped conclusions: the constant-phase full-spectrum obstruction R (including R'), the genuinely complex first-order construction C, and the exact local real standing-wave control S, with their stated scaling and geometry.",
    "",
    "R retains a>0, positive integer n and b=a+n*pi for the radial base, and the stipulated physical constant-phase real-angular two-sphere assumptions for R'. The unit phase, real harmonic, finite-degree entire incident part and complete boundary traces are kept. C uses the exact roots in the two submitted rational intervals, the complex dipole base and the full coefficient-one plane-minus-base incidence derivative. S uses the real cosine interpolation near pi and 2*pi. All shape parameters are real, and all local-domain conclusions are restricted to sufficiently small parameters.",
    "",
    "No critical errors or gaps were detected. First unsupported or false line within this scope: **none**. No new assumption or proof repair was needed. Outside this scope, the first open implication is from C's common first derivative to an exact nonlinear equal-data family; that implication and any continuation to epsilon=1 remain unproved. The original single-plane problem is unresolved.",
    "",
    "## Dependencies and evidence",
    "",
    "The mathematical audit uses the actual written deductions, the replayed finite ball-arithmetic certificate, the applicable primary shape-derivative theorem, the exact spherical-function formulas, exterior uniqueness and the standard analytic implicit-function theorem. Independent review agreement is not a proof premise. The complete dependency graph is [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd).",
    "",
    "The finite replay exited zero with Python 3.12.14, python-flint 0.7.1 and FLINT 3.2.0, at 768-bit precision. The entire output equals the submitted JSON, including all 128 row-bound strings. Each root bracket has exact width 1/(1000*2^320); the finite tail constant is approximately 4.4102898739e-273, strictly below 10^-200 by exact rational arithmetic. Approximate values here describe the certificate; the rigorous inequalities use its exact rational/ball data.",
    "",
    "[Finite audit](certificate_audit/RESULT.md), [replayed certificate](certificate_audit/replayed_certificate.json), [exact artifact comparison](certificate_audit/artifact_comparison.json), [raw stdout](certificate_audit/replay_stdout.log), [raw stderr](certificate_audit/replay_stderr.log), and [execution metadata](certificate_audit/replay_metadata.json) are retained. The finite result is only one premise of the infinite C proof.",
    "",
    "[Independent R/S/topology audit](radial_topology_audit/RESULT.md) and its 24 [ordered checks](radial_topology_audit/ordered_checks.json) reconstruct those dependencies separately. The root's complete checks appear below and all machine records are preserved in [memory_snapshot](memory_snapshot).",
    "",
    "## Sequential deductions",
    "",
]
for record in parent_records:
    lines += ["### " + record["location"], ""]
    if "hypotheses" in record:
        lines += ["- **" + k + "**: " + value for k, value in record["hypotheses"].items()]
    for detail in record.get("details", []):
        lines.append("- " + detail)
    lines.append("")

lines += ["## Reference checks", ""]
for record in records["reference_checks"]:
    lines += ["### " + record["location"], ""]
    for key in ["referenced_statement", "arxiv_result_assessment", "context_expansion", "downstream_check", "details", "source_inspection"]:
        if record.get(key):
            lines += [record[key], ""]
    sources = record.get("sources", []) + ([record["source"]] if record.get("source") else [])
    lines += ["- [Primary source " + str(i + 1) + "](" + url + ")" for i, url in enumerate(sources)]
    lines.append("")

lines += [
    "## Reproducibility and completion",
    "",
    "From the verification workspace, replay the unchanged submitted certificate with a fresh output destination:",
    "",
    "```powershell",
    "& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -X utf8 'results/" + run_id + "/certificate_audit/certify_complex_dipole.py' --output 'results/" + run_id + "/certificate_audit/reproduction_fresh.json'",
    "```",
    "",
    "The proof of all tail indices is written analysis in C Sections 5-7 and audited above; no finite replay alone certifies it. Primary Kirsch source access, exact hash, extraction and rendered formulas are retained in radial_topology_audit. Source-access failures and successful installed-tool fallbacks are recorded there as operational events, not mathematical errors.",
    "",
    "The native JSON was validated and written using the prescribed verification tools. All " + str(len(records["statement_checks"])) + " statement records and " + str(len(records["reference_checks"])) + " reference records contain no critical errors or gaps. The supplied proof is accepted under the strict zero-error, zero-gap rule. No formal proof-assistant claim is made.",
    "",
    "No frozen source, other workspace, Git branch, canonical control state, publication or Goal status was modified. No runtime or package was installed. [STATE_DELTA.json](STATE_DELTA.json) records only this scoped audit outcome. [CHECKSUMS.sha256](CHECKSUMS.sha256) covers the immutable output set; the host-managed live log is excluded.",
    "",
]
with (out / "RESULT.md").open("x", encoding="utf-8", newline="\n") as handle:
    handle.write("\n".join(lines))

delta = {
    "run_id": run_id,
    "RH_MODE": "AUDIT_RH",
    "history_visibility": "Submitted packet and primary evidence only",
    "terminal_verdict": "PROVED",
    "verification_verdict": "correct",
    "accepted_scope": ["R including constant-phase extension R'", "C exact physical first-order solvability and every fixed C^m remainder", "S exact local standing-wave zero scattering", "Stated rotation, scaling, geometry and limitations"],
    "critical_errors": [],
    "gaps": [],
    "first_unproved_or_false_line_within_scope": None,
    "outside_scope_first_open_arrow": "C first-order common outgoing derivative -> exact nonlinear equal-data continuation",
    "original_single_plane_problem": "unresolved",
    "canonical_control_changes": [],
    "git_changes": [],
    "goal_status_changes": [],
    "done_when_met": ["Complete submitted R/C/S reasoning audited", "Finite certificate replayed and compared exactly", "Primary references checked with arxiv-first then web fallback", "All findings persisted", "Verification JSON validated and successfully written"],
}
with (out / "STATE_DELTA.json").open("x", encoding="utf-8", newline="\n") as handle:
    json.dump(delta, handle, ensure_ascii=False, indent=2)
    handle.write("\n")

graph = '''flowchart TD
  INPUT[Exact submitted scope and hypotheses]
  K[Kirsch Theorem 2.1 and fixed-domain proof]
  SHAPE[Complete physical shape derivative with varying incidence]
  DLMF[Exact DLMF identities and recurrences]
  ARB[Exact roots and verified finite Acb inverse]
  SEM[Version-matched Arb/Acb inverse semantics]
  COMM[Angular identity and exact infinite commutator]
  TRI[Tridiagonal tail-sum reduction]
  TAIL[All-order Hankel and row estimates]
  INV[Full l-infinity Neumann inverse]
  DECAY[Supergeometric forcing and solution decay]
  ROWS[All original rows including zero and one]
  OUT[Spatial convergence and outgoing Poisson identification]
  POLAR[Global analytic real velocities with polar zeros]
  TOPO[Fixed collar H1 to every fixed Cm far field]
  C[Scoped Theorem C]
  REAL[Complete constant-phase modal equations]
  RES[Finite annular resonance energy bound]
  DIRAC[Two nonzero Dirac singularities modulo finite harmonics]
  R[Theorem R and R prime]
  IFT[Real analytic implicit function theorem at pi and 2pi]
  S[Theorem S exact local zero scattering]
  GEO[Small real radial graphs and scaling]
  ACCEPT[PROVED for the complete submitted scoped object]
  OPEN[Unproved nonlinear continuation outside scope]
  INPUT --> COMM
  INPUT --> REAL
  INPUT --> IFT
  INPUT --> GEO
  K --> SHAPE
  K --> TOPO
  DLMF --> ARB
  SEM --> ARB
  DLMF --> TAIL
  COMM --> TRI
  TRI --> INV
  ARB --> INV
  TAIL --> INV
  INV --> DECAY
  TAIL --> DECAY
  DECAY --> ROWS
  TRI --> ROWS
  DECAY --> OUT
  ROWS --> POLAR
  OUT --> C
  POLAR --> C
  SHAPE --> C
  TOPO --> C
  SHAPE --> REAL
  REAL --> DIRAC
  RES --> DIRAC
  DLMF --> DIRAC
  DIRAC --> R
  IFT --> S
  GEO --> C
  GEO --> R
  GEO --> S
  C --> ACCEPT
  R --> ACCEPT
  S --> ACCEPT
  C -. does not establish .-> OPEN
'''
with (out / "DEPENDENCY_GRAPH.mmd").open("x", encoding="utf-8", newline="\n") as handle:
    handle.write(graph)

excluded = {out / "log.md", out / "CHECKSUMS.sha256"}
files = sorted(path for path in out.rglob("*") if path.is_file() and path not in excluded and "__pycache__" not in path.parts)
checksum_lines = [hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.relative_to(out).as_posix() for path in files]
with (out / "CHECKSUMS.sha256").open("x", encoding="utf-8", newline="\n") as handle:
    handle.write("\n".join(checksum_lines) + "\n")
for line in checksum_lines:
    expected, relative = line.split("  ", 1)
    assert hashlib.sha256((out / relative).read_bytes()).hexdigest() == expected
print(json.dumps({"status": "audit_packet_written", "statement_checks": len(records["statement_checks"]), "reference_checks": len(records["reference_checks"]), "critical_errors": 0, "gaps": 0, "checksummed_files": len(files), "verification_json_sha256": hashlib.sha256((out / "verification.json").read_bytes()).hexdigest()}))
