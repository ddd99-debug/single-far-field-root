"""Bind an ACTUAL C152 native result; never infer acceptance from process exit."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

A = Path(__file__).resolve().parents[1]
P = A / "native/generation/results/c152" / (sys.argv[1] if len(sys.argv) > 1 else "review_001")
sha = lambda b: hashlib.sha256(b).hexdigest()
response = json.loads((P / "ACTUAL_RESPONSE.json").read_bytes())
returned = json.loads((P / "NATIVE_RETURN_BINDING.json").read_bytes())
started = json.loads((P / "NATIVE_CALL_STARTED.json").read_bytes())
wire = json.loads((P / "WIRE_REQUEST_BINDING.json").read_bytes())
assert returned["native_run_id"] == started["native_run_id"]
assert returned["verdict"] == response["verdict"]
assert sha((P / "NATIVE_REQUEST.json").read_bytes()) == started["request_sha256"] == returned["request_sha256"]
assert sha((P / "NATIVE_REQUEST.json").read_bytes()) == wire["native_request_sha256"]
assert sha((P / "REQUEST.json").read_bytes()) == wire["author_request_sha256"]
assert sha((P / "NATIVE_VERIFICATION.json").read_bytes()) == returned["native_verification_sha256"]
assert json.loads((P / "NATIVE_VERIFICATION.json").read_bytes()) == response
for line in (P / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
    digest, rel = line.split("  ", 1)
    assert sha((P / rel).read_bytes()) == digest
verdict = response["verdict"]
base = {
    "at": datetime.now(timezone.utc).isoformat(),
    "activation_id": "C152_20261020T142647Z",
    "native_run_id": returned["native_run_id"],
    "native_verdict": verdict,
    "native_channel": started["channel"],
    "round_verdict": "CHECKPOINT",
    "statement_sha256": sha((P / "STATEMENT.md").read_bytes()),
    "complete_proof_sha256": sha((P / "PROOF.md").read_bytes()),
    "author_request_sha256": wire["author_request_sha256"],
    "actual_wire_request_sha256": returned["request_sha256"],
    "native_verification_sha256": returned["native_verification_sha256"],
    "actual_response_copy_sha256": sha((P / "ACTUAL_RESPONSE.json").read_bytes()),
    "response_copies_semantically_equal": True,
    "frozen_author_bytes_unchanged": True,
    "requested_model": started["requested_model"],
    "requested_effort": started["requested_effort"],
    "provider_backend_attestation": "UNKNOWN",
    "formalization": "NONE",
    "coordinator_contributed_mathematics": True,
    "coordinator_is_not_independent_verifier": True,
    "independence": "Installed native verifier in a separate owned process and native context; author/coordinator are separate from that review.",
}
if verdict == "correct":
    assert P.name == "review_001", "Scope list must be rewritten against any repaired packet, never reused automatically"
    base["accepted"] = [
        "Exactly STATEMENT.md clauses 1--5 with their fixed K, original unit incident wave, full eigenspaces and full far fields.",
        "Complete finite resonance-event count with every multiplicity, including the exact thin-shell bound.",
        "Doubled signed-permutation orbit injection C[H delta] direct-sum C[H delta] into a matching shell eigenspace.",
        "All-rho physical exclusion for k^2<=19*pi^2/(4*r_*^2), and <=24*pi^2/(4*r_*^2) for body-diagonal incidence.",
        "All-frequency physical exclusion for 0<rho<=sqrt(2)/(5*r_*), including the complete actual annihilator identity and strict separation.",
        "For each fixed incident direction, only finitely many collision pairs (rho,k) in every compact positive frequency band.",
    ]
    base["excluded"] = [
        "All-rho exclusion at every original positive k; individual remaining complete isolated blocks",
        "An exact physical counterexample or a certified surviving match",
        "The conditional high-frequency proposal and any global-in-frequency finiteness based on it",
        "Post-freeze actual derivative/energy attacks and their mechanism countermodels",
        "Any enlarged complete-Xi interval, new middle, C0=0 transport, general T_QN or CB",
        "Lean/Horizon formalization, worldwide-first novelty, canonical promotion",
    ]
    target = P / "ACCEPTANCE.json"
else:
    base["accepted"] = []
    base["mathematical_rejection_or_other_return"] = response
    base["repair_policy"] = "Preserve this packet and return; at most one justified separate repair under the task contract."
    target = P / "RETURN_SCOPE_NOT_ACCEPTED.json"
with target.open("x", encoding="utf-8") as f:
    json.dump(base, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps({"native_verdict": verdict, "native_run_id": base["native_run_id"], "binding_file": str(target), "round_verdict": "CHECKPOINT"}))
