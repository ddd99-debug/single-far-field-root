"""Aggregate persisted findings and write the strict output through repository API."""
from pathlib import Path
import hashlib
import json
from audit_support import api, ROOT, RUN

OUT = Path(__file__).resolve().parent
statements = api.memory_query(RUN, "statement_checks", limit=10000, reverse=False)["items"]
references = api.memory_query(RUN, "reference_checks", limit=10000, reverse=False)["items"]
critical, gaps = [], []
for entry in statements + references:
    record = entry["record"]
    critical.extend(record.get("critical_errors", []))
    gaps.extend(record.get("gaps", []))
    if record.get("critical_error"):
        critical.append(record["critical_error"])

assert len(statements) == 41
assert len(references) == 5
algebra = json.loads((OUT / "independent_exact_checks.json").read_text(encoding="utf-8"))
assert len(algebra["checks"]) == 47 and all(algebra["checks"].values())
assert not critical and not gaps, "Findings require a revised summary and concrete repair hints."
payload = {
    "verification_report": {
        "summary": (OUT / "report_summary.txt").read_text(encoding="utf-8").strip(),
        "critical_errors": critical,
        "gaps": gaps,
    },
    "verdict": "correct" if not critical and not gaps else "wrong",
    "repair_hints": "",
}
api.memory_append(RUN, "events", {
    "event":"reference_fallback_complete",
    "detail":"Three search_arxiv_theorems calls were attempted before web search; all were blocked by approval policy. Official arXiv PDFs and NIST DLMF supplied matching primary statements. No negative retrieval result was treated as a false theorem.",
})
api.memory_append(RUN, "events", {
    "event":"exact_algebra_complete",
    "passed":47,
    "harness_notes":"Initial checks compared an expanded polynomial with an unexpanded expression, and a zero radical expression before rational simplification. These verifier-script assertions were corrected; no submitted mathematical equality failed. Final source and raw successful output retained.",
})
api.memory_append(RUN, "verification_reports", {"event_type":"synthesized_report", "payload":payload})
validation = api.validate_verification_output(payload)
assert validation["valid"], validation
(OUT / "validation.json").write_text(json.dumps(validation,indent=2)+"\n",encoding="utf-8")
receipt = api.write_verification_output(RUN,payload)
saved = json.loads((OUT / "verification.json").read_text(encoding="utf-8"))
assert saved == payload
assert receipt["status"] == "ok"

freeze = {}
for relative in [
    f"results/{RUN}/prompt.md", "AGENTS.md", ".codex/config.toml", "mcp/server.py",
    ".agents/skills/verify-sequential-statements/SKILL.md",
    ".agents/skills/check-referenced-statements/SKILL.md",
    ".agents/skills/synthesize-verification-report/SKILL.md",
]:
    path = ROOT / relative
    freeze[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
(OUT / "INPUT_CHECKSUMS.json").write_text(json.dumps(freeze,indent=2)+"\n",encoding="utf-8")
api.memory_append(RUN, "events", {
    "event":"verification_complete",
    "statement_records":len(statements), "reference_records":len(references),
    "critical_errors":len(critical), "gaps":len(gaps),
    "output_path":receipt["output_path"],
    "canonical_state_modified":False,
})

# Snapshot the final memory records; canonical state is never edited.
snapshot = OUT / "memory_snapshot"
snapshot.mkdir(exist_ok=True)
for path in sorted((ROOT / "memory" / RUN).glob("*")):
    if path.is_file():
        (snapshot / path.name).write_bytes(path.read_bytes())

# The live launcher log is deliberately excluded; all stable artifacts are hashed.
paths = sorted(p for p in OUT.rglob("*") if p.is_file()
               and p.name not in {"CHECKSUMS.sha256","log.md"}
               and "__pycache__" not in p.parts)
lines = [hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.relative_to(OUT).as_posix() for p in paths]
(OUT / "CHECKSUMS.sha256").write_text("\n".join(lines)+"\n",encoding="utf-8")
for line in lines:
    digest, relative = line.split("  ",1)
    assert hashlib.sha256((OUT / relative).read_bytes()).hexdigest() == digest
print(json.dumps({**receipt,"validation":validation,"statement_records":len(statements),
                  "reference_records":len(references),"exact_checks":47,
                  "hashed_artifacts":len(lines)},indent=2))
