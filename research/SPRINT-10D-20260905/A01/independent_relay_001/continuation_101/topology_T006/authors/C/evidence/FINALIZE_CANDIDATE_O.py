"""Artifact-only finalization: byte checks, one text insertion, diffs and bindings.

No PDE computation, certificate replay or verification-service call.
Run from the generation workspace using its existing Python interpreter.
"""
from pathlib import Path
import datetime
import difflib
import hashlib
import json

own = Path(__file__).resolve().parent.parent
evidence = own / "evidence"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

expected = {
    "PROOF.md": "9478b8cef8bf8824e7d153cd94fe6cfc34cdac01c436ea333adb99095a6c7fa9",
    "INFINITE_OUTER_WALL_TEST.md": "d006ff067a749da9d9b43b3522f57dc8ef4fd138d0ee9b39c6ecb9ef40a9f3d3",
    "CANDIDATE_O_STATEMENT.md": "a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518",
    "CANDIDATE_O_PROOF.md": "9cee821dcf706549ced9f576a3f615c0a68c2497156328714588ffe5d5fe114b",
    "evidence/CANDIDATE_O_PROOF_v0.md": "b95ae24b2cf29c765d7a730b440e1a984f72d544e03aaf7537d5723df869e21a",
    "CANDIDATE_O_PROOF_v2.md": "81e02294d6def78c4b94fc1510d260ba91da1d901950628aed1f6be48d968d93",
}
for name, digest in expected.items():
    assert sha(own / name) == digest, f"Preserved bytes changed: {name}"

before_binding = sha(evidence / "CANDIDATE_O_BINDING.json")
old = (own / "CANDIDATE_O_PROOF.md").read_bytes().decode("utf-8")
anchor = "For completeness the two control denominators require no finite certificate."
assert old.count(anchor) == 1
addition = """We also spell out the real outer normal constants used below. For l=0,3 the already proved identity phi_l(b)=0 says that the two real vectors (j_l(b),y_l(b)) and (j_l(a),y_l(a)) are proportional. Neither vector is zero by the Wronskian. Thus their proportionality factor is real and nonzero and equals

    E_l=H_l(b)/H_l(a),
    (j_l(b),y_l(b))=E_l*(j_l(a),y_l(a)).

Using the same Wronskian at b gives

    phi_l'(b)=j_l'(b)y_l(a)-y_l'(b)j_l(a)
             =[j_l'(b)y_l(b)-y_l'(b)j_l(b)]/E_l
             =-1/(b^2 E_l),                    l=0,3.

In degree zero H_0(r)=-i e^(ir)/r and b-a=2*pi, so E_0=a/b and phi_0'(b)=alpha0=-1/(ab). Consequently beta0=phi_3'(b)=-1/(b^2 E_3) is real and nonzero, and the actual seed's full outer normal trace is

    q_b=partial_r U0(b)=e^(i chi)*(alpha0+beta0*zeta*P3).

This is the normal derivative of the actual inner field on the spherical outer wall; no other scattered field or boundary density is substituted.

"""
final = old.replace(anchor, addition + anchor)
assert final.replace(addition, "", 1) == old

def write_new(path, data):
    if path.exists():
        assert path.read_bytes() == data, f"Refusing to overwrite different artifact: {path.name}"
    else:
        path.write_bytes(data)

write_new(own / "CANDIDATE_O_STATEMENT_final.md", (own / "CANDIDATE_O_STATEMENT.md").read_bytes())
write_new(own / "CANDIDATE_O_PROOF_final.md", final.encode("utf-8"))

def save_diff(before, after, destination):
    text = "".join(difflib.unified_diff(
        before.read_text(encoding="utf-8").splitlines(keepends=True),
        after.read_text(encoding="utf-8").splitlines(keepends=True),
        fromfile=before.relative_to(own).as_posix(),
        tofile=after.relative_to(own).as_posix(), n=3))
    write_new(destination, text.encode("utf-8"))

save_diff(evidence / "CANDIDATE_O_PROOF_v0.md", own / "CANDIDATE_O_PROOF.md", own / "CANDIDATE_O_pre_review_repair.diff")
save_diff(own / "CANDIDATE_O_PROOF.md", own / "CANDIDATE_O_PROOF_final.md", own / "CANDIDATE_O_final.diff")

statement = (own / "CANDIDATE_O_STATEMENT.md").read_text(encoding="utf-8")
body = statement[statement.index("Fix k>0"):].strip()
checks = {
    "all_required_parts_present": all(marker in final for marker in [
        "# lemma R:", "# lemma C1:", "# lemma C2:", "# lemma C3:",
        "# lemma C3b:", "# lemma C5:", "# lemma O1:", "# lemma O2:",
        "# lemma O3:", "# theorem O:"]),
    "statement_copied_exactly_in_proof": body in final,
    "explicit_recurrence_4": "[rho_R(s,theta)^h]_(n-j)/h! * partial_r^h U_j(R,theta).    (4)" in final,
    "inner_support_induction_present": "This proves the induction using ONLY the inner geometry" in final,
    "finite_trial_observation_scope": "For any fixed finite-dimensional analytic family of trial outer graphs" in final,
    "all_outer_eliminated_before_Z": "Every outer radial graph sufficiently close to b" in final,
    "explicit_compact_cover": "Cover the compact lambda cylinder by finitely many" in final,
    "no_missing_theorem_C_reference": "as in theorem C" not in final,
    "only_final_addition_is_radial_identity": final.replace(addition, "", 1) == old,
    "original_binding_unchanged": sha(evidence / "CANDIDATE_O_BINDING.json") == before_binding,
    "all_preserved_bytes_unchanged": all(sha(own / n) == h for n, h in expected.items()),
}
assert all(checks.values()), checks
binding = {
    "observed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "selected_statement": "CANDIDATE_O_STATEMENT_final.md",
    "selected_proof": "CANDIDATE_O_PROOF_final.md",
    "statement_sha256": sha(own / "CANDIDATE_O_STATEMENT_final.md"),
    "proof_sha256": sha(own / "CANDIDATE_O_PROOF_final.md"),
    "final_diff_sha256": sha(own / "CANDIDATE_O_final.diff"),
    "pre_review_repair_diff_sha256": sha(own / "CANDIDATE_O_pre_review_repair.diff"),
    "preserved_first_binding_sha256": before_binding,
    "preserved_files": expected,
    "basis": "9cee821d first bound proof plus only explicit real E_0,E_3 / Wronskian normal-constant derivation",
    "v2_state": "Preserved additional completeness expansion made before latest steering; not selected as the final base",
    "provenance": "Author assembly revisions before independent review; no service rejection, submission or inherited acceptance",
    "artifact_checks": checks,
    "mathematical_verification": "NOT_SUBMITTED",
}
write_new(evidence / "CANDIDATE_O_BINDING_final.json", (json.dumps(binding, indent=2) + "\n").encode("utf-8"))
print(json.dumps(binding, indent=2))
