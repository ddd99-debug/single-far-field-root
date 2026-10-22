# Whole N41 native result: rejected

execution_backend: PHAROS. Worker stage11n, continuation round43.
Exactly one fact_submit; no retry, no repair, no narrowed statement and no successor.

The original coherent conditional N41 source 8a60d5bf823868e5 was submitted
in full, with statement and proof byte-identical to the source. The actual
native result is accepted=false, verdict=wrong, zero critical errors and
THREE gaps. No fact_id was returned and no new fact exists for this object.
Positive comments on calculations in the diagnostic are not acceptance of
a fragment or of the whole cost theorem. The earlier author/preflight and
independent no-substantive-gap opinions do not override this verdict.

Run: 20261022T071840Z_6cd647ce7bee.
Started: 2026-10-22T07:18:40.503269+00:00.
Native return: 2026-10-22 07:30:45 UTC.
Automatic verification GM: cf7d08d1bfb44699.
Original source fresh readback after the call: unverified, fact_id null.
The accepted seed be009316fe50f7a8 is unaffected.

## Exact submission and provenance

S SHA256: 6cd647ce7bee717887a5ccac4e5574949cf84b66282330eaa68d9bd99cd46627.
P SHA256: 0d978ad0e03d1d9705677f3914d85df07300a72557459bafd61efd58da39eaae.
Request SHA256: 3086400a9f29eff9003fc2b5df44be10b26b51aad9982b2d93593e145a623fc7.
Declared predecessors: be009316fe50f7a8, 710f3a7e2925744b,
edce6d1507222d53, 3079f11ab880c409.
external_refs=[]; glossary_introduces={}; source_id=8a60d5bf823868e5.

The whole original source, all five files and exact native evidence were
bound before the call. The entire original N41 S/P/RESULT/SOURCE_READINGS/
SELF_AUDIT, report and independent opinion were personally read. Carrying
seed proof interfaces, including the fixed-order cap bootstrap at lines
958–975, were read. The complete seed S/P match accepted be009 after one
terminal LF each. The full internal N41 transmission/tail arguments were
not substituted by seed or N37 acceptance.

The actual call request includes the seed fact in predecessors and intuition.
The preserved verifier-run user payload contains exactly the submitted S/P,
but not that seed fact literal or the intuition text. This is an observed
payload binding, not speculation about backend implementation. The submitted
mathematical text still described the seed through unsigned GM history and
did not give its signed same-family dependency explicitly. Metadata alone
did not meet the verifier's in-text construction/dependency requirement.
No source text has been repaired after this rejection.

## Entire terminal diagnostic

{
  "verification_report": {
    "summary": "Reviewed the proof sequentially. The nonzero-Dirichlet Schur identity, density transport, leading balanced range, finite-column tail argument, and deduction of the necessary cost inequality are consistent under the requisite geometric and seed hypotheses. The explicitly conditional estimates (I1)-(I3) are not themselves treated as proved conclusions. However, additional essential construction and tuning properties are imported from the unsigned seed without being fully specified as hypotheses or established by this proof. The cited facts 710f3a7e2925744b, edce6d1507222d53 and 3079f11ab880c409 support their stated fixed-domain and compatibility scopes, but do not supply this toroidal construction at those scopes. The full submitted statement therefore does not pass the required self-containedness and dependency checks.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Statement, section 1: finite design, actual material D_h, retuning map and seed interface",
        "issue": "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone. The actual family is specified as the seed's smoothed drilled toroidal housing with the same real root and six retuning controls, without defining that smoothing construction, the control family T_u, or the selected root branch. The smooth embedded routes with straight normal end collars and controlled curvature used in proof section 4 are also supplied only by reference to the seed. Likewise the complex width is inherited without stating the kernel-extension condition needed for the Y estimates. GM a57548fcb044f7fd is expressly unsigned, and the cited predecessors do not define this family. No project glossary is present to resolve these construction-specific references. Giving (I1)-(I3) explicitly does not specify these additional geometric hypotheses."
      },
      {
        "location": "Proof, section 2: perturbation to the actual root; section 4: uniform closed-cavity comparison and transmission estimate",
        "issue": "The proof invokes u_h=O(h^3) and a uniformly small form perturbation at that same root to obtain the uniform complementary inverse and closed-cavity estimates. It does not prove the existence and size of this branch, or give a signed citation establishing the required coefficient bounds for the actual control family. These are not consequences of (I1)-(I3), which concern fields, moments and cap conormals. In particular, a real root of the displayed Schur equation alone does not imply that its deformation is close to the identity. The fixed-domain scope of 710f3a7e2925744b does not supply this missing uniform geometric input. The weighted transmission calculation is coherent once that input is granted, but its application to the asserted actual family, and hence the uniform bound (4.1)/(R1), remains conditional on an additional unstated or unproved input."
      },
      {
        "location": "Statement, section 5, and proof, section 9: whole-wall geometric ledger",
        "issue": "The complete normal tubular-radius bound c_m h^2/k and its preservation under retuning are attributed to seed P section 9 instead of being proved here or linked to a signed fact. The proof mentions curvature and nonlocal separation, but does not establish the quantitative local graph bounds and separation for a specified smoothing and control family. A rounding-width label and qualitative route disjointness alone do not establish the asserted global normal injectivity radius. These geometric conclusions are outside the explicitly listed conditional interfaces (I1)-(I3), so the full ledger remains unsupported in this submission."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Make the construction and dependency boundary explicit. Either state a fully conditional theorem listing the route geometry, smoothing, control-map regularity, small-root bounds, admissible complex width and geometric ledger as hypotheses, or prove/cite those inputs. In particular, supply a signed same-family result giving u_h=O(h^3), the corresponding uniform form and local coefficient bounds, and the global tubular-radius estimate. The fact graph contains the closely matching toroidal construction be009316fe50f7a8: its statement items 2 and 4 and proof sections 3-4 and 9 address these inputs. If this is the intended seed, explicitly identify the design, controls and root with that fact and cite the applicable portions; do not silently substitute a different family. Retain the conditional status of (I1)-(I3) unless their exact versions are separately established. The Schur, moment-range and far-field quotient calculations can then be retained."
}

## Scope and next step

The complete object is unaccepted. Its conditional cost conclusion must
not be used as native truth or as a newly verified route-stop theorem.
The diagnostic identifies missing construction/dependency binding:
the actual routes/smoothing/control/root and admissible kernel width;
the small-root and uniform coefficient/form bounds; and the full tubular
radius preserved under tuning. It points to accepted be009 statement
items 2 and 4, proof sections 3–4 and 9, as the relevant same-family source.

A possible next task, only if main assigns it, is an explicit provenance
integration into this SAME complete theorem: identify the exact finite
design, controls and root with accepted be009 in the statement/proof,
cite the applicable clauses, and retain I1–I3 and every original scope
limit. This round makes no revised candidate and does not claim those
citations automatically resolve every check. No new geometry, target,
ordinary inner/outer channel, extra theorem or mathematical computation
was introduced.

Route worth continuing: uncertain for the same-object dependency repair;
no continued gate work in this round. The previous frozen-design
bounded-profile route remains parked as a research judgment; this rejected
packet supplies no native proof of that judgment. Changing-design, actual
outer phase, ordinary inner-wall and nonlinear budgets remain separate.
No original CB pair or full uniqueness theorem is obtained.

## Preservation and personal reading

Packet: workers/stage11n/results/n41_gate_n43/.
REQUEST.json, unchanged S.md/P.md, original five files, full source and
predecessor responses, PRE_SUBMISSION_BINDING.json, RESPONSE.native.json,
RESPONSE.result.json, VERIFICATION.json, TERMINAL_DIAGNOSTIC.md,
TERMINAL_BINDING.json and automatic verification/source readbacks are saved.
The complete actual log is preserved as VERIFIER_LOG.full.md:
7,006 lines, 406,615 bytes, SHA256
c4fd94726e4bca9ee2d6ae2a167ead0288a8aa29449258be60f38858acb030a5.
Actual log path:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T071840Z_6cd647ce7bee/log.md

The ENTIRE terminal diagnostic was personally read, including all three
gaps and the full repair hints, and compared exactly with the native
response. The full 7,006-line log was preserved but NOT personally read
in full. Personal log reading: lines 1–95, 925–1035, final 100 lines,
plus all of the 22-line verification.json. Actual S/P were compared as
complete exact strings in the verifier user payload. No accepted fact
readback is applicable because the result was rejected.

No retry/repair, new actor/helper, additional gate, mathematical compute,
external message/upload, private sibling memory, root/control/fact edit,
model/account/Goal/2D change or automatic successor occurred.
The timestamped natural report and final publication binding are written
under worker_report/stage11n and this packet before natural return.

