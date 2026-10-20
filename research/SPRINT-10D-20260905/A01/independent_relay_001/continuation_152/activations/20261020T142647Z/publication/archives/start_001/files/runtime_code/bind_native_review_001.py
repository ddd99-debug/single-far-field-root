from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

A = Path(__file__).resolve().parents[1]
O = A / "native/generation/results/c152"
P = O / "review_001"
now = datetime.now(timezone.utc).isoformat()
sha = lambda b: hashlib.sha256(b).hexdigest()
response = json.loads((P / "ACTUAL_RESPONSE.json").read_bytes())
binding = json.loads((P / "NATIVE_RETURN_BINDING.json").read_bytes())
wire = json.loads((P / "WIRE_REQUEST_BINDING.json").read_bytes())
assert response["verdict"] == binding["verdict"] == "correct"
assert binding["native_run_id"] == "20261020T093651Z_686660aac6e7"
assert sha((P / "NATIVE_REQUEST.json").read_bytes()) == binding["request_sha256"] == wire["native_request_sha256"]
assert sha((P / "NATIVE_VERIFICATION.json").read_bytes()) == binding["native_verification_sha256"]
assert json.loads((P / "NATIVE_VERIFICATION.json").read_bytes()) == response
for row in json.loads((P / "PACKET_SHA256.json").read_bytes())["files"]:
    raw = (P / row["path"]).read_bytes()
    assert len(raw) == row["bytes"] and sha(raw) == row["sha256"]

accepted = [
    "Complete finite INITIAL field-period atlas for the original N inner disk, all mu and both original phases, with complete closed source cycles and full-dimensional physical open matches.",
    "Exact real-rim Cauchy jump and complete nearby-wall representation, retaining both Green terms and the incident-plane compensation.",
    "Correct full three-variable soft-map conormal and initial nonnull estimates, including the right-cap modulus bound; no axial-only real-part bound promoted to the full cap.",
    "Complete LOCAL source motion inside the paid initial neighborhoods, with root/source/target margins and all swept sides retained.",
]
excluded = [
    "New actual field domain outside the complete old atlas",
    "Strict growth of the original complete-Xi interval",
    "Full-I complete inner-disk history",
    "New useful same-Q middle",
    "T_QN or general CB uniqueness",
    "C0=0 transport extension",
    "Lean/Horizon formal verification or canonical promotion",
    "All other author/coordinator diagnoses outside this frozen packet",
]
acceptance = {
    "at": now, "round_verdict": "CHECKPOINT",
    "native_verdict": "correct", "native_run_id": binding["native_run_id"],
    "statement_sha256": wire["statement_sha256"],
    "new_proof_sha256": wire["new_proof_sha256"],
    "author_request_sha256": wire["author_request_sha256"],
    "actual_native_request_sha256": binding["request_sha256"],
    "actual_native_response_sha256": binding["native_verification_sha256"],
    "accepted": accepted, "excluded": excluded,
    "provider_backend_attestation": "UNKNOWN",
    "requested_model": "gpt-6-astra", "requested_effort": "ultra",
    "formalization": "NONE", "mathematical_repairs_after_rejection": 0,
    "pre_dispatch_wire_packaging_failure_preserved": True,
    "original_frozen_packet_unchanged": True,
}
with (P / "ACCEPTANCE.json").open("x", encoding="utf8") as f:
    json.dump(acceptance, f, indent=2)

previous = O / "author_pre_native_return"
previous.mkdir(exist_ok=False)
for name in ("RESULT.md", "ACCEPTED_SCOPE_MAP.md", "RESUME.md",
             "PAUSE_HANDOFF.md", "STATE_DELTA.json", "CHECKSUMS.sha256",
             "VALIDATION.json", "COMPLETE_CLASS_HISTORY.md"):
    shutil.copyfile(O / name, previous / name)

first_arrow = (
    "The original correlated physical double-wall Cauchy data must supply a "
    "finite compatible full-dimensional continuation of the actual exterior "
    "germ over the ENTIRE prescribed K_in^tr, with both phases, every mu, original "
    "root labels, jumps, sides, nonzero compensation and positive compact margins. "
    "For the explicit period route, the complete future source cycles and their "
    "lifted transitions must remain in paid actual-field charts with cumulative "
    "motion controlled; this finite family has not been constructed."
)
next_decision = (
    "Prioritize a genuinely new three-complex-variable analytic-domain certificate "
    "at the fixed negative-b_s inner-disk history, derived from the actual correlated "
    "D/Q Cauchy data, with a positive radius and original-branch open matching. "
    "Do not continue refining the initial period/conormal estimates or the paid outer flow. "
    "This is one recommendation, not authorization or dispatch of C152."
)
final = f"""# C152 final mathematical result

Verdict: **CHECKPOINT**. Final mathematical assessment: {now}.

The complete physical-source seed and the full-I B/O pieces remain the C150
baseline. C152 has NOT paid the entire inner residual disk, enlarged the
complete original Xi interval, or obtained a new useful same-Q middle.
T_QN and general CB uniqueness remain unresolved.

## Strongest new verified object

One new frozen restricted packet, review_001, received an actual native
**correct** return: `{binding['native_run_id']}`.
The packet constructs complete field-representing cycles for the entire
INITIAL N inner disk: auxiliary soft-shell boundaries cover cap and rim;
complete affine spheres in existing field charts cover N strips and the
remaining planar part. The full Green form, both phases, all mu, physical
open matches, real-rim jump and plane compensation are retained.

It also proves the corrected full-map initial conormal estimate and local
source motion. With g=tau grad theta, J=I+i t g^T and n_tau=J^(-T)n,
the full-patch estimate is

    |n_tau dot n_tau| >= (n_h^2+n_eta^2)/(2 sqrt(2)).

The right-cap geometry supplies a positive initial ratio. This repairs
the overbroad axial interpretation in coordinator006/007, whose original
bytes and separate erratum are preserved. It does not give the ratio or
field-domain clearance at arbitrary future complex sources.

## Correctness, novelty and terminal contribution

The actual native verdict binds only the four conclusions in the frozen
STATEMENT and its supplied proof/dependency bodies. The initial period
construction is an explicit application of existing physical compatibility
and Green theory; no world-first claim is made. The full-map estimate is
a verified repair and local tool. Neither is a new physical state or a
new actual continuation domain.

The contact-front, generic double-layer calibration, mixed-branch failure
and full-old-atlas membership assessment remain AUTHOR_RESEARCH except
for the precise real jump and local facts included in review_001.
They cannot inherit the packet's verdict. Their concrete failures and the
coordinator's correction remain available in author_math_memory and
coordinator_inputs.

The primary tangential mechanism does not supply a positive analytic
radius merely from fixed-order regularity. The actual two-wall alternative
requires the exterior jump U, and its corrected full-cycle implementation
still lacks the integrated source-domain estimate. Failure of these
estimates is not a theorem of physical noncontinuation.

## Complete original Xi interval

Exactly the inherited interval remains:

    [b,b+s_tr],  s_tr=min(s0,mu_src/(4 M1)),
    M1=1+max |Y'| on the original short target interval.

The original C0!=0 transport restriction remains. The requested interval
I=[b,b+2R_g] is NOT paid for the complete inner disk or complete Xi.
The B/O complement alone remains paid on I. The full nonzero ambient
compensation -U_sigma^G, original roots, side faces and mu comparisons
have not been removed. The new auxiliary cycles do not replace Xi.

## Unique first unpaid arrow

{first_arrow}

The unchanged axial cap history makes the remaining negative-b_s depth
explicit (proof_steps/0008). A positive reference leaf collar is not an
estimate covering that depth. No finite-atlas omission has been called a
kernel contact, actual singularity or maximal-domain boundary.

## Unique next recommendation

{next_decision}

## Actual review and provenance

- Frozen statement: review_001/STATEMENT.md.
- Complete new proof: review_001/PROOF.md.
- Actual wire input, with complete dependency text: review_001/NATIVE_REQUEST.json.
- Exact source commitments and scope: review_001/DEPENDENCY_BINDINGS.json and DEPENDENCIES.json.
- Actual native return and binding: review_001/NATIVE_VERIFICATION.json and NATIVE_RETURN_BINDING.json.
- Precise acceptance/exclusions: review_001/ACCEPTANCE.json.
- Original author REQUEST and its pre-dispatch packaging failure are retained.

No new formalization was performed. The native review is a mathematical
model review, not Lean. The existing Horizon endpoint was unavailable at
the recorded initial diagnostic; no service was installed, upgraded or
restarted. There is no canonical promotion or automatic next round.

This is an early mathematical checkpoint after the primary mechanism,
the actual two-sided alternative, the repaired complete-cycle test and
the full-old-atlas assessment. It is not a claim that the ten-hour hard
end or a permission/resource limit was reached. Operational closure is
reported separately in the final receipt.
"""
for name in ("FINAL_RESULT.md", "RESULT.md"):
    (O / name).write_text(final, encoding="utf8", newline="\n")
scope = f"""# Final C152 accepted scope

Actual native run: `{binding['native_run_id']}`, verdict **correct**.
The exact byte-bound request/response and four accepted clauses are in
review_001/ACCEPTANCE.json. No old return was attached to a changed proof.

""" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(accepted)) + """

## Not accepted by that return

""" + "\n".join("- " + s for s in excluded) + """

All C150 acceptances and their original scope are unchanged. The previous
author scope map is preserved in author_pre_native_return/ACCEPTED_SCOPE_MAP.md.
That report was accurate before the native return and is now historical.
The full Xi interval remains [b,b+s_tr], not the full requested I.
"""
(O / "ACCEPTED_SCOPE_MAP.md").write_text(scope, encoding="utf8")
for name in ("RESUME.md", "PAUSE_HANDOFF.md"):
    old = (previous / name).read_text(encoding="utf8")
    (O / name).write_text(
        "# Final coordinator update\n\n"
        f"At {now}, review001 actually returned correct only for its initial/local scope. "
        "See FINAL_RESULT.md and review_001/ACCEPTANCE.json. The complete original "
        "Xi interval is unchanged and no new middle was obtained. No new model "
        "work is requested; coordinator owns publication and process closure. "
        "Old Goal remains read-only; no C152 dispatch. Operational status follows "
        "in the separate terminal receipt.\n\n"
        "## Historical author handoff before the native return\n\n" + old,
        encoding="utf8",
    )
state = json.loads((previous / "STATE_DELTA.json").read_bytes())
state["coordinator_actual_native_update"] = acceptance
state["first_unpaid_arrow"] = first_arrow
state["unique_next_recommendation"] = next_decision
state["complete_Xi_interval_unchanged"] = True
state["new_useful_middle"] = False
(O / "STATE_DELTA.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf8")
(O / "DECISION.json").write_text(json.dumps({
    "at": now, "status": "CHECKPOINT", "mathematical_status": "CHECKPOINT",
    "T_QN_status": "UNRESOLVED", "CB_status": "UNRESOLVED",
    "accepted_packet": "review_001", "native_verdict": "correct",
    "complete_Xi_interval": "[b,b+s_tr], unchanged",
    "new_field_domain": False, "new_useful_middle": False,
    "first_unpaid_arrow": first_arrow, "unique_next_recommendation": next_decision,
    "auto_next_round": False,
}, indent=2) + "\n", encoding="utf8")
audit = {
    "at": now, "original_frozen_packet_byte_check": "PASS",
    "wire_request_and_actual_return_binding": "PASS",
    "mathematical_scope": "EXACTLY_REVIEW001_STATEMENT_CLAUSES_1_TO_4",
    "frozen_old_or_new_proof_modified": False,
    "previous_author_reports_preserved": str(previous.relative_to(O)),
}
(O / "FINAL_BYTE_AUDIT.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf8")
lines = []
for path in sorted(O.rglob("*")):
    if path.is_file() and path != O / "CHECKSUMS.sha256":
        lines.append(f"{sha(path.read_bytes())}  {path.relative_to(O).as_posix()}")
(O / "CHECKSUMS.sha256").write_text("\n".join(lines) + "\n", encoding="utf8")
print(json.dumps({"bound_native_verdict": "correct", "round_verdict": "CHECKPOINT",
                  "checksummed_math_files": len(lines), "frozen_packet_unchanged": True}))
