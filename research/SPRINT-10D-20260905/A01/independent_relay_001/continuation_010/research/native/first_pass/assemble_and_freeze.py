"""Assemble this continuation's authored packet and hash only allowed paths."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

root = Path(__file__).resolve().parents[3]
out = root / "results/relay001/continuation_010"
logs = root / "logs/relay001/continuation_010"
refs = root / "data/relay001/continuation_010.refs"
mem = root / "memory/relay001/continuation_010"
input_file = root / "data/relay001/continuation_010.md"


def relative(p):
    return p.relative_to(root).as_posix()


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def write_json(name, obj):
    (out / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


packets = [out / n for n in (
    "analytic_gauge.md", "global_cauchy_attack.md", "original_target_attack.md"
)]
for packet in packets:
    if not packet.is_file():
        raise SystemExit(f"Not ready: missing {relative(packet)}")

original = input_file.read_text(encoding="utf-8-sig")
mathematical_statement = original.split("\n\n", 1)[1].split("## Independent research protocol", 1)[0].rstrip()
assert "Fix the already specified real number k > 0" in mathematical_statement
assert "Resolve either of these exact alternatives:" in mathematical_statement
assert "finite-mode matching" in mathematical_statement
(out / "ORIGINAL_INPUT_FROZEN.md").write_bytes(input_file.read_bytes())

header = """# Working blueprint: continuation 010

Terminal verdict: CHECKPOINT. This document contains complete scoped author
proof packets and an explicitly unresolved original target. No original
verified proof is claimed. Separate controller verification of the scoped
packets is pending. See RESULT.md and VERIFICATION_HANDOFF.md.

The original mathematical statement is reproduced verbatim at the end.
The administrative current input is preserved in ORIGINAL_INPUT_FROZEN.md.

"""
text = header
for packet in packets:
    text += "\n---\n\n<!-- Complete current packet: " + packet.name + " -->\n\n"
    text += packet.read_text(encoding="utf-8-sig") + "\n"
text += "\n---\n\n# Original target: unresolved\n\n## statement\n\n"
text += mathematical_statement
text += """

## proof status

No complete proof of alternative A or construction for alternative B has
been obtained. The preceding local and conditional results do not discharge
this statement. The selected route's first unresolved implication is the
supergeometric incoming-coefficient condition for the particular analytic
shell at a fixed nonzero parameter. Its small-parameter plane endpoint is
excluded, so a further original-target mechanism would still be needed.

The current input assigns separate scoped verification to the controller.
No native proof-service call on a partial original proof was made, and no
blueprint_verified.md is published for this unresolved statement.
"""
(out / "blueprint.md").write_text(text, encoding="utf-8")
assert mathematical_statement in (out / "blueprint.md").read_text(encoding="utf-8")
assert not (out / "blueprint_verified.md").exists()

timestamp = datetime.now(timezone.utc).isoformat()
write_json("STATE_DELTA.json", {
    "problem_id": "relay001/continuation_010",
    "contract_revision": "A_INDEPENDENT_RELAY_V1_20260908",
    "RH_MODE": "RETHLAS_ONLY", "device": "A", "terminal_verdict": "CHECKPOINT",
    "canonical_state_modified": False, "goal_modified": False,
    "original_alternative_A": "unresolved", "original_alternative_B": "unresolved",
    "full_original_candidate": False,
    "scoped_author_claims": [
        {"id": "C010-AG", "packet": relative(packets[0]),
         "claim": "Actual analytic realization of every exact canonical shell and graph jet",
         "status": "complete scoped proof candidate; independent verification pending"},
        {"id": "C010-GC", "packet": relative(packets[1]),
         "claim": "Exact constructive global Cauchy criterion and local plane exclusion, including actual nearby pair separation",
         "status": "complete scoped proof candidate; independent verification pending"},
        {"id": "C010-PH", "packet": relative(packets[2]),
         "claim": "Independent physical bounded-component/phase-winding reduction and scoped countertests",
         "status": "complete scoped proof candidate; independent verification pending"}
    ],
    "first_open_arrow": "For the actual canonical analytic shell at a fixed nonzero t, limsup_l(max_m |Z_lm(t)|/(2l+1)!!)^(1/l)=0",
    "verification_service_invoked": False,
    "verification_reason": "Controller owns fresh scoped verification; no complete original proof exists",
    "frozen_at_utc": timestamp
})
write_json("verification_status.json", {
    "verify_proof_service_called": False,
    "real_verifier_json_available": False,
    "original_blueprint_verified": False,
    "scoped_controller_verification": "pending",
    "explanation": "This is a status record, not fabricated verifier output. Actual Arb and Fraction computation outputs are separately retained."
})

sources = []
url_map = {
    "stefanov_scattering.pdf": "https://www.math.purdue.edu/~stefanov/publications/SCATTERING.pdf",
    "stefanov_scattering.txt": "https://www.math.purdue.edu/~stefanov/publications/SCATTERING.pdf",
    "dlmf_10_50.html": "https://dlmf.nist.gov/10.50",
    "dlmf_10_60.html": "https://dlmf.nist.gov/10.60"
}
for p in sorted(refs.rglob("*")):
    if p.is_file():
        sources.append({
            "path": relative(p), "sha256": sha(p), "bytes": p.stat().st_size,
            "source_type": "supplied context" if "optional_complete_proofs" in p.parts or p.name.startswith("OPTIONAL_") else "fresh public-source material or extraction",
            "url": url_map.get(p.name),
            "use_boundary": "See the relevant proof packet and native search memory; no historical verdict is a premise."
        })
write_json("SOURCE_MANIFEST.json", {
    "input": {"path": relative(input_file), "sha256": sha(input_file)},
    "native_contract": {"path": "AGENTS.md", "sha256": sha(root / "AGENTS.md")},
    "sources": sources,
    "primary_source_reading": "Stefanov PDF downloaded, extracted with installed pdftotext, and relevant statements/proofs read; other literature provenance is in original_target_attack.md and native memory."
})

native_log = logs / "native.log"
snapshot = logs / "native_log_at_freeze.snapshot.log"
if native_log.is_file():
    snapshot.write_bytes(native_log.read_bytes())
write_json("EXECUTION_PROVENANCE.json", {
    "frozen_at_utc": timestamp,
    "workspace": str(root),
    "interpreter_executed": sys.executable, "python_version": sys.version,
    "math_worker_requests": [
        {"task": "analytic_gauge", "model": "gpt-6-astra", "reasoning_effort": "ultra", "fork_turns": "none"},
        {"task": "original_target", "model": "gpt-6-astra", "reasoning_effort": "ultra", "fork_turns": "none"}
    ],
    "lead_policy": "Configured gpt-6-astra/ultra as required; no downgraded or replacement model request",
    "history_visibility": "Current input, selected supplied references, public primary literature, fresh current-lane work",
    "memory_initialized_before_reasoning": True,
    "preliminary_judgment_saved_before_selected_old_proofs": True,
    "runtime_installed_or_modified": False,
    "git_publication_B_goal_control_actions": False,
    "proof_verifier_invoked": False,
    "proof_verifier_reason": "No full original candidate; scoped verifier belongs to separate controller",
    "commands": [
        "authorized_python results/relay001/continuation_010/analytic_gauge_seed_replay.py --output logs/relay001/continuation_010/analytic_gauge_seed_replay.json",
        "authorized_python results/relay001/continuation_010/check_exact_identities.py",
        "pdftotext -layout data/relay001/continuation_010.refs/global_sources/stefanov_scattering.pdf data/relay001/continuation_010.refs/global_sources/stefanov_scattering.txt",
        "authorized_python results/relay001/continuation_010/assemble_and_freeze.py"
    ],
    "raw_runtime_log": relative(native_log),
    "runtime_log_snapshot": relative(snapshot) if snapshot.exists() else None,
    "live_log_exclusion": "native.log and run_status.json are runtime-owned mutable files; immutable snapshot is hashed instead",
    "rejected_versions_preserved": True
})
write_json("PRE_REVEAL_FREEZE.json", {
    "frozen_at_utc": timestamp,
    "full_original_candidate": False,
    "verification_feedback_received": False,
    "status": "Scoped author candidates frozen before controller verification",
    "candidates": [{"path": relative(p), "sha256": sha(p)} for p in packets + [out / "blueprint.md"]],
    "source_manifest_sha256": sha(out / "SOURCE_MANIFEST.json"),
    "execution_provenance_sha256": sha(out / "EXECUTION_PROVENANCE.json"),
    "verifier_output": None,
    "verifier_status_record": relative(out / "verification_status.json")
})

excluded = {logs / "native.log", logs / "run_status.json", out / "CHECKSUMS.sha256"}
files = [p for base in (out, logs, mem, refs) for p in base.rglob("*")
         if p.is_file() and p not in excluded and "__pycache__" not in p.parts]
checksum_text = "".join(f"{sha(p)}  {relative(p)}\n" for p in sorted(files))
(out / "CHECKSUMS.sha256").write_text(checksum_text, encoding="utf-8")
print(json.dumps({
    "terminal_verdict": "CHECKPOINT", "files_hashed": len(files),
    "blueprint_sha256": sha(out / "blueprint.md"),
    "original_statement_preserved": True,
    "verified_original_file_exists": (out / "blueprint_verified.md").exists()
}, indent=2))
