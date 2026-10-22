"""Read only listed workspace inputs; write only this R001 results directory."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

ROOT = Path.cwd().resolve()
OUT = (ROOT / "results/cb2d/CB2D-R001-20261016/R001").resolve()
assert OUT.is_relative_to(ROOT)
REF = "data/cb2d/CB2D-R001-20261016.refs/"


def file_record(path):
    p = (ROOT / path).resolve()
    assert p.is_relative_to(ROOT)
    data = p.read_bytes()
    return {"path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
            "line_count": len(data.decode("utf-8-sig").splitlines())}


def save(name, value):
    p = OUT / name
    assert p.resolve().is_relative_to(OUT)
    p.write_text(json.dumps(value, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


full = {
    "AGENTS.md": "Current local contract, including overriding R017 overlay",
    "data/cb2d/CB2D-R001-20261016.md": "Authoritative original physical problem; only direction override changes",
    "input/USER_REQUEST.md": "R017 root request",
    "input/TASK.md": "Current task and endpoint interface",
    "input/MATH_TARGETS.md": "Exact N2[2] scope and screens",
    "input/SOURCE_MAP.json": "Source provenance and read limitations",
    "input/MANIFEST.json": "Expected task hashes",
    "input/PROJECT_BINDING.json": "Supplied binding only; no live service/Git/Goal query",
    "input/RUN_CLOCK.json": "Unique T0 and hard end",
    "input/EXACT_INPUTS.json": "Historical staged byte bindings; not proof reading",
    "input/INPUT_BINDING.json": "Supplied exact-input bindings",
    ".agents/skills/obtain-immediate-conclusions/SKILL.md": "Local skill; fixed-file override applied",
    ".agents/skills/construct-counterexamples/SKILL.md": "Local skill; fixed-file override applied",
    ".agents/skills/search-math-results/SKILL.md": "Local skill; prohibited theorem/memory tools not used",
    REF+"R001_FULL_SOURCE.md": "Full source/flux proof; one-material Gram scope",
    REF+"R001_ERRATA.md": "Full errata; no inherited acceptance",
    REF+"R001_GEOMETRY.md": "Full exposed-geometry proof; hidden-fluid and nesting limitations",
    REF+"R001_BOUNDARY_ORDER.md": "Full local boundary-order proof; not needed in selected new probe",
    REF+"R016_REPORT.md": "Full report and historical failures",
    REF+"R016_PROOF_INVENTORY.md": "Full inventory; no acceptance inherited",
    REF+"R016_REVIEW_SCOPE.md": "Full independent review scope, EPERM missing replay preserved",
    REF+"R016_C001.md": "Full body, reread in two untruncated ranges; no program replay",
    REF+"R016_MAIN003.md": "Full body, reread in two untruncated ranges; no program replay",
    REF+"R015_MAIN004.md": "Full body, two untruncated ranges; off-root source/body signs",
}
entries = []
for path, purpose in full.items():
    entries.append({**file_record(path), "read_scope": "FULL_TEXT_INSPECTED", "purpose": purpose})
for name in ["R016_R004.md", "R016_R005.md", "R016_SOURCE_FLOOR.md", "R016_P002.md"]:
    entries.append({**file_record(REF+name), "read_scope": "METADATA_LINE_COUNT_AND_HASH_ONLY",
                    "purpose": "Staged body NOT mathematically read or used; only summaries/scopes read elsewhere"})
now = datetime.now(timezone.utc).isoformat()
save("READ_LEDGER.json", {
    "recorded_at_utc": now,
    "history_visibility": "Current root packet and explicitly staged historical references; no current author feedback",
    "entries": entries,
    "truncation_note": "An initial combined tool response was truncated. Carrying C001, MAIN003 and review-scope texts were subsequently read in complete untruncated responses.",
    "not_read": ["outside-workspace files", "global skills", "current R017 author drafts", "historical unstaged code/certificates"],
})

manifest = json.loads((ROOT/"input/MANIFEST.json").read_text(encoding="utf-8-sig"))
exact = json.loads((ROOT/"input/EXACT_INPUTS.json").read_text(encoding="utf-8-sig"))
binding = json.loads((ROOT/"input/PROJECT_BINDING.json").read_text(encoding="utf-8-sig"))
checks = []
for item in manifest["files"]:
    actual = file_record("input/"+item["path"])
    ok = actual["bytes"] == item["bytes"] and actual["sha256"] == item["sha256"]
    checks.append({**actual, "expected_sha256": item["sha256"], "match": ok})
for item in exact["files"]:
    actual = file_record(REF+item["id"]+".md")
    ok = actual["bytes"] == item["bytes"] and actual["sha256"] == item["sha256"]
    checks.append({**actual, "expected_sha256": item["sha256"], "match": ok,
                   "staged_local_field_remap": item["local"]})
actual = file_record("data/cb2d/CB2D-R001-20261016.md")
checks.append({**actual, "expected_sha256": binding["problem_sha256"],
               "match": actual["sha256"] == binding["problem_sha256"]})
save("INPUT_CHECK.json", {"recorded_at_utc": now, "checks": checks,
                           "all_match": all(x["match"] for x in checks),
                           "live_service_binding_claimed": False})
assert all(x["match"] for x in checks), "Input hash mismatch; preserve INPUT_CHECK and inspect."

freeze = OUT/"FIRST_REPORT_FREEZE.json"
if not freeze.exists():
    save("FIRST_REPORT_FREEZE.json", {
        "recorded_at_utc": now,
        "first_report": file_record("results/cb2d/CB2D-R001-20261016/R001/FIRST_REPORT.md"),
        "prompt_visible_text": file_record("results/cb2d/CB2D-R001-20261016/R001/PROMPT_R001.txt"),
        "prompt_encoding": "Visible text saved UTF-8; not claimed to be original transport bytes",
        "current_author_feedback_received": False,
        "current_author_drafts_read": False,
    })
print(json.dumps({"input_hash_checks": len(checks), "all_match": True,
                  "read_entries": len(entries), "recorded_at_utc": now}, indent=2))
