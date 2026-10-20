"""Final exact C152 object-binding audit; not another mathematical verdict."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os

A = Path(__file__).resolve().parents[1]
G = A / "native/generation"
O = G / "results/c152"
P = O / "review_001"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
acceptance = json.loads((P / "ACCEPTANCE.json").read_bytes())
native = json.loads((P / "NATIVE_VERIFICATION.json").read_bytes())
request = json.loads((P / "REQUEST.json").read_bytes())
wire = json.loads((P / "NATIVE_REQUEST.json").read_bytes())
assert native["verdict"] == acceptance["native_verdict"] == "correct"
assert request == wire
assert (P / "REQUEST.json").read_bytes() == (P / "NATIVE_REQUEST.json").read_bytes()
assert request["statement"] == (P / "STATEMENT.md").read_bytes().decode("utf8")
assert request["proof"] == (P / "PROOF.md").read_bytes().decode("utf8")
for name, key in [
    ("STATEMENT.md", "statement_sha256"),
    ("PROOF.md", "complete_proof_sha256"),
    ("REQUEST.json", "author_request_sha256"),
    ("NATIVE_REQUEST.json", "actual_wire_request_sha256"),
    ("NATIVE_VERIFICATION.json", "native_verification_sha256"),
]:
    assert sha(P / name) == acceptance[key], name
assert json.loads((P / "ACTUAL_RESPONSE.json").read_bytes()) == native

frozen_checks = []
for line in (P / "CHECKSUMS.sha256").read_text(encoding="utf8").splitlines():
    digest, rel = line.split("  ", 1)
    assert sha(P / rel) == digest, rel
    frozen_checks.append({"path": rel, "sha256": digest, "equal": True})

bodies = []
for row in json.loads((P / "DEPENDENCY_BINDINGS.json").read_bytes())["bindings"]:
    path = G / row["frozen_copy"]
    raw = path.read_bytes()
    assert len(raw) == row["bytes"] and hashlib.sha256(raw).hexdigest() == row["sha256"]
    decoded = raw.decode("utf-8-sig")
    assert decoded in request["proof"], path
    bodies.append({"path": row["frozen_copy"], "sha256": row["sha256"],
                   "role": row["role"], "complete_body_in_consumed_proof": True})

mandatory = [
    "RESULT.md", "CANDIDATE_FAMILY.md", "RESONANCE_LEDGER.md",
    "PHYSICAL_TRACE_MATCH.md", "REALIZATION_OR_EXCLUSION.md",
    "ACCEPTED_SCOPE_MAP.md", "READ_SCOPE.json", "STATE_DELTA.json",
    "DEPENDENCY_GRAPH.mmd", "CHECKSUMS.sha256",
]
assert all((O / name).is_file() for name in mandatory)
post = [
    "ISOLATED_SURVIVOR_ATTACK.md", "ACTUAL_OPERATOR_TEST.md", "HIGH_FREQUENCY_TEST.md"
]
result = {
    "at": datetime.now(timezone.utc).isoformat(),
    "activation_id": "C152_20261020T142647Z",
    "native_run_id": acceptance["native_run_id"],
    "native_verdict": native["verdict"],
    "round_verdict": "CHECKPOINT",
    "audit_type": "Exact byte/consumed-body and delivery completeness check, not a new proof review.",
    "coordinator_is_not_independent_verifier": True,
    "author_and_wire_identical_bytes": True,
    "response_copies_semantically_equal": True,
    "response_copy_bytes_identical": (P / "ACTUAL_RESPONSE.json").read_bytes() == (P / "NATIVE_VERIFICATION.json").read_bytes(),
    "frozen_checks": frozen_checks,
    "full_dependencies": bodies,
    "mandatory_deliveries": [{"path": name, "bytes": (O / name).stat().st_size,
                               "sha256": sha(O / name)} for name in mandatory],
    "postfreeze_author_only": [{"path": name, "sha256": sha(O / name),
                                 "inherited_acceptance": False} for name in post],
    "all_rho_all_k_exclusion": "UNPROVED",
    "exact_physical_counterexample": "NONE",
    "isolated_surviving_pair": "UNDECIDED; existence not asserted",
    "general_T_QN_and_CB": "UNRESOLVED",
    "Xi_interval": "[b,b+s_tr], C0!=0, unchanged",
    "new_middle": False,
    "formalization": "NONE",
    "execution_compliance": "ROLE_CAP_EXCEEDED; preserved separately from mathematical acceptance.",
    "new_model_calls": 0,
}
path = A / "runtime/COORDINATOR_FINAL_MATH_AUDIT.json"
assert not path.exists()
tmp = path.with_suffix(".json.tmp")
tmp.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
os.replace(tmp, path)
print(json.dumps({"native_run": result["native_run_id"], "frozen_checks": len(frozen_checks),
                  "full_dependency_bodies": len(bodies), "mandatory_deliveries": len(mandatory),
                  "round": result["round_verdict"], "new_model_calls": 0}))
