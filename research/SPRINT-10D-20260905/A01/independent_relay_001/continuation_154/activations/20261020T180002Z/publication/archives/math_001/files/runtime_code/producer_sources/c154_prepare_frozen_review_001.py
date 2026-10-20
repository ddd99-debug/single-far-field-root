from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
O=A/"native/generation/results/c154"
C=O/"candidate_002"
P=O/"review_001"
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8",newline="\n")

assert not P.exists()
freeze=json.loads((C/"FREEZE.json").read_bytes())
for row in freeze["objects"]:
    raw=(A/"native/generation"/row["path"]).read_bytes()
    assert len(raw)==row["bytes"] and sha(raw)==row["sha256"],row["path"]
P.mkdir()

supplement=r"""# Coordinator carrying clarification: entire outgoing uniqueness

This short standard implication is supplied explicitly for the symmetry
projection argument. It is an author-side mathematical contribution and is
part of the proof being submitted, not an independent verdict or a new
hypothesis.

Let \(h\) solve \((\Delta+k^2)h=0\) on all of \(\mathbb R^3\), \(k>0\),
and be outgoing outside a ball. Green's identity on a full real ball gives
\(\Im\int_{\partial B_R}\overline h\,\partial_rh=0\), because the volume
energy is real and there is no inner boundary or singular source. The complete
differentiated outgoing expansion supplied in the carrying foundation then
gives \(k\|h^\infty\|_{L^2(S^2)}^2=0\). All-mode Rellich implies \(h=0\)
outside that ball, and analytic unique continuation gives \(h=0\) everywhere.
Every finite signed-coordinate transform of an entire plane combination
remains entire; every such transform of an outgoing scattered field remains
outgoing. Hence the nonzero incident combinations displayed in candidate_002
cannot be the negatives of outgoing fields on the connected exterior.
"""
(P/"COORDINATOR_CLARIFICATION.md").write_text(supplement,encoding="utf8",newline="\n")
statement=(C/"STATEMENT.md").read_text(encoding="utf8")
statement += "\n\nReview scope: verify the complete three-claim regional theorem with all carrying proofs. The general A154, remaining-regime research notes, and general CB uniqueness are not asserted. Correctness of these claims does not certify literature priority or later author diagnostics.\n"
(P/"STATEMENT.md").write_text(statement,encoding="utf8",newline="\n")
body=(C/"REVIEW_PACKET.md").read_text(encoding="utf8")
proof=body+"\n\n"+supplement
(P/"PROOF.md").write_text(proof,encoding="utf8",newline="\n")
shutil.copyfile(C/"DEPENDENCIES.md",P/"DEPENDENCIES.md")
shutil.copyfile(C/"FREEZE.json",P/"AUTHOR_FREEZE.json")
save(P/"DEPENDENCY_BINDINGS.json",{
    "at":datetime.now(timezone.utc).isoformat(),
    "sources":[],
    "carrying_bodies_fully_embedded_in_proof":True,
    "author_packet":{"path":str(C/"REVIEW_PACKET.md"),"bytes":len((C/"REVIEW_PACKET.md").read_bytes()),"sha256":sha((C/"REVIEW_PACKET.md").read_bytes())},
    "scope":"Full exact candidate_002 and unchanged candidate_001 proof/foundation, plus explicit entire outgoing uniqueness clarification.",
    "old_acceptance_not_inherited":True,
    "unproved_L_W_A154_excluded":True
})
save(P/"REQUEST.json",{
    "at":datetime.now(timezone.utc).isoformat(),
    "role":"fresh_non_author_native_verifier",
    "statement_file":"STATEMENT.md","proof_file":"PROOF.md",
    "instruction":"Independently reconstruct the complete frozen claims and every carrying dependency; do not presume either correctness or error. Preserve every gap and actual verdict.",
    "requested_model":"gpt-6-astra","requested_reasoning_effort":"ultra",
    "max_native_inflight":1,"authors_are_not_final_reviewers":True,
    "dispatch_status":"NOT_DISPATCHED"
})
request={"statement":(P/"STATEMENT.md").read_text(encoding="utf8"),"proof":(P/"PROOF.md").read_text(encoding="utf8")}
save(P/"NATIVE_REQUEST.json",request)
save(P/"WIRE_BODY_BINDING.json",{
    "native_interface_fields":["statement","proof"],
    "statement_utf8_sha256":sha(request["statement"].encode()),
    "proof_utf8_sha256":sha(request["proof"].encode()),
    "saved_statement_raw_sha256":sha((P/"STATEMENT.md").read_bytes()),
    "saved_proof_raw_sha256":sha((P/"PROOF.md").read_bytes()),
    "decoded_proof_byte_equal_to_saved":request["proof"].encode()==(P/"PROOF.md").read_bytes(),
    "actual_built_native_prompt_not_yet_observed":True
})
rows=[{"path":p.name,"bytes":len(p.read_bytes()),"sha256":sha(p.read_bytes())}for p in sorted(P.iterdir()) if p.is_file()]
save(P/"FROZEN_MANIFEST.json",{"at":datetime.now(timezone.utc).isoformat(),"files":rows,"self_hash_excluded":True,"model_dispatched":False})
print(json.dumps({"review_packet":str(P),"proof_bytes":len((P/"PROOF.md").read_bytes()),"proof_sha256":sha((P/"PROOF.md").read_bytes()),"native_dispatched":False}))
