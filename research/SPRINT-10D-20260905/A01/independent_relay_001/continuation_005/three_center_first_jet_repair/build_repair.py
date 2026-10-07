"""Create the narrow V2 repair while preserving every other source byte."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import difflib

out = Path(__file__).resolve().parent
c005 = out.parent
source = c005 / "three_center_attack/THREE_CENTER_FIRST_JET_BARRIER.md"
response = c005 / "verification/M26_three_center_first_jet_v1/response.raw.json"
expected_source = "775a7c8fc39f23b5fd76458e12467e7a8a14c3cd3e1753e8c5a6f888fd1a93d8"
expected_response = "1947c420c389bf86228895cce2cecffb9b4e1569697bc761c884f53c40556d91"
sha = lambda data: hashlib.sha256(data).hexdigest()
before = source.read_bytes()
raw_response = response.read_bytes()
assert sha(before) == expected_source, "Source differs from the reviewed frozen V1."
assert sha(raw_response) == expected_response, "Native response differs from the reviewed one."
report = json.loads(raw_response)
assert report["verdict"] == "wrong"
assert len(report["verification_report"]["critical_errors"]) == 0
assert len(report["verification_report"]["gaps"]) == 1

newline = b"\r\n" if b"\r\n" in before else b"\n"
def block(text):
    return text.encode("utf-8").replace(b"\n", newline)

replacements = [
    (
        "research packet, 2026-09-09. No native verifier is called here.",
        "research packet, 2026-09-09. No native verifier is called here.\n"
        "\n"
        "V2 narrowly repairs the final paragraph of Section 6 and makes the\n"
        "unit incident direction explicit. The frozen V1 and its actual M26\n"
        "native wrong response are preserved. This repaired version has not\n"
        "been submitted to a native verifier by this repair packet.",
    ),
    (
        r"For the original fixed \(k>0,d\), the two-center proof's proposed next"
        "\nstep does not extend merely by eliminating independent phases from:",
        r"For the original fixed \(k>0\) and \(d\in S^2\), the two-center"
        "\nproof's proposed next step does not extend merely by eliminating\n"
        "independent phases from:",
    ),
    (
        r"Choose a unit vector \(e\perp d\). Set",
        r"Fix \(k>0\) and the unit incident direction \(d\in S^2\)."
        "\n" + r"Choose a unit vector \(e\perp d\). Set",
    ),
    (
        "For a general proposed zero surface, one must impose the differentiated\n"
        "rank conditions along its tangent directions, or equivalently the\n"
        "phase-transport identities (6.1) restricted to those directions.\n"
        "The first-order elimination system alone omits this integrability\n"
        "requirement. Equation (6.4) is an explicit second-order obstruction,\n"
        "not an assumption of generic complex codimension.",
        "On a general proposed actual zero surface, the phase-transport\n"
        "identities (6.1), restricted to its tangent directions, are necessary.\n"
        "The tangential derivatives of both the zero equations and the rank\n"
        "conditions must also vanish. These differentiated constraints are not\n"
        "asserted to imply phase transport on an arbitrary singular phase branch.\n"
        "\n"
        "More precisely, in the local algebraic system (3.5), let a differentiable\n"
        r"feasible lift \(\tau\) satisfy \(F(x,\tau(x))=0\), where"
        "\n" + r"\(x=(\rho,z)\) and \(F=(F_1,F_2,F_3)\). For a spatial tangent"
        "\n" + r"\(T\), put \(J=D_tF(x,\tau(x))\) and let \(p_T\) be the Cayley"
        "\n" + r"phase velocity prescribed by (6.1), namely"
        "\n" + r"\((p_T)_j=(1+\tau_j^2)(D_TR_j-D_Tz)/2\). Define the prescribed"
        "\nphysical derivative of the full constraint vector by\n"
        r"\(D_T^{\rm phys}F=D_xF[T]+Jp_T\). Differentiating the feasible"
        "\nbranch and subtracting gives exactly\n"
        r"\["
        "\n" + r" D_T^{\rm phys}F=J(p_T-D_T\tau)."
        "\n" + r"\]"
        "\n"
        "Thus vanishing of all the differentiated constraints yields only\n"
        r"\(p_T-D_T\tau\in\ker J\). If \(J\) is injective, it yields"
        "\n" + r"\(p_T=D_T\tau\), which is the phase-transport condition for the lift;"
        "\nthe converse follows from the same identity. The exhibited branch\n"
        "has this injectivity by (4.2). No injectivity or separate kernel\n"
        "argument is supplied for arbitrary singular branches here, so phase\n"
        "transport must remain a separate necessary compatibility there.\n"
        "\n"
        "The first-order elimination system alone omits this compatibility.\n"
        "Equation (6.4) is an explicit second-order obstruction, not an\n"
        "assumption of generic complex codimension.",
    ),
    (
        "**Proposition.** For any fixed finite number of real centers, nonzero\n"
        "complex monopole coefficients, and the coefficient-one plane",
        r"**Proposition.** Fix \(k>0\) and \(d\in S^2\). For any fixed finite"
        "\nnumber of real centers, nonzero complex monopole coefficients, and the\n"
        "coefficient-one plane",
    ),
]

after = before
for old, new in replacements:
    old_bytes, new_bytes = block(old), block(new)
    assert after.count(old_bytes) == 1, "Each narrow edit must match exactly once."
    after = after.replace(old_bytes, new_bytes, 1)
assert source.read_bytes() == before

target = out / "THREE_CENTER_FIRST_JET_BARRIER_FROZEN_V2.md"
assert not target.exists(), "Preserve an existing frozen repair; create a new version instead."
target.write_bytes(after)
diff = "".join(difflib.unified_diff(
    before.decode("utf-8").splitlines(keepends=True),
    after.decode("utf-8").splitlines(keepends=True),
    fromfile="three_center_attack/THREE_CENTER_FIRST_JET_BARRIER.md",
    tofile="three_center_first_jet_repair/THREE_CENTER_FIRST_JET_BARRIER_FROZEN_V2.md",
))
(out / "V1_TO_V2.diff").write_text(diff, encoding="utf-8", newline="")
assert source.read_bytes() == before
assert response.read_bytes() == raw_response

manifest = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "contract": "A_INDEPENDENT_RELAY_V1_20260908",
    "device": "A",
    "configured_model": "gpt-6-astra",
    "configured_reasoning_effort": "ultra",
    "original_goal": "UNRESOLVED",
    "source_file": "continuation_005/three_center_attack/THREE_CENTER_FIRST_JET_BARRIER.md",
    "source_sha256": sha(before),
    "source_unchanged": True,
    "actual_v1_response": "continuation_005/verification/M26_three_center_first_jet_v1/response.raw.json",
    "actual_v1_response_sha256": sha(raw_response),
    "actual_v1_verdict": "wrong",
    "actual_v1_critical_errors": 0,
    "actual_v1_gaps": 1,
    "actual_v1_response_unchanged": True,
    "v2_file": target.name,
    "v2_sha256": sha(after),
    "narrow_literal_replacements": len(replacements),
    "all_other_bytes_preserved": True,
    "source_newline": "CRLF" if newline == b"\r\n" else "LF",
    "scope_of_changes": [
        "Identify V2 and preserve actual V1 native wrong history.",
        "Make k>0 and d in S2 explicit in the main scope, construction and Section 7 proposition.",
        "Restrict phase-transport equivalence to an injective phase Jacobian and the full differentiated zero/rank vector.",
        "Leave singular-branch phase transport as a separate necessary compatibility.",
    ],
    "certificate_constants_changed": False,
    "certificate_rerun": False,
    "v2_native_submitted_by_this_packet": False,
    "v2_native_verdict": None,
    "B_actions": False,
    "published": False,
}
(out / "REPAIR_MANIFEST.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(manifest, ensure_ascii=False, indent=2))
