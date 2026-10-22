# Complete finite-multiplet gate: rejected as written

Native outcome: **accepted=false; verdict=wrong; one critical error and two
gaps; no fact_id and no accepted fact.** Exactly one fact_submit was made.
The task's one-call authorization is exhausted. No repair submission or new
proof direction was started after the verdict.

Run: 20261022T005407Z_ab6456367a3a
Session: 01a16119-e412-7c63-b142-f7352ef92b27
Started: 2026-10-22T00:54:07.876963+00:00
Native verification entry: d19223a115891ee3
Terminal entry timestamp: 2026-10-22T01:08:14.594563+00:00

## Exact defects and their effects

1. **Inverse norm convention.** N27_P §11 after (11.2) and main §8 before
   (8.1) write ||(A-ikG)^(-1)||<=1/(k g), with g=lambda_min(G), without
   an operator-norm label. The statement defaults matrices to Frobenius norm.
   The verifier supplies the allowed A=0 countertest:
   ||(-ikG)^(-1)||_F=k^(-1)(sum_j lambda_j(G)^(-2))^(1/2)>1/(k g)
   for n>1. The written inequality is therefore false. Its repair hint is
   to label the operator norm explicitly, or pay sqrt(n) for Frobenius.
   This is not a rejection of the passive class itself, but the incorrect
   estimate prevents acceptance of the submitted proof.
2. **Undefined port matrix.** Statement E uses W E and range(W E) without
   defining W there. Its definition in the proof does not satisfy the
   self-contained-statement requirement. The additional-port assertion also
   needs its own rectangular evaluation matrix and index range in S.
3. **Analytic-wall interface.** The additional target analytic wall space,
   complexified charts and bounded restriction map are not specified.
   “A further stated width margin” is not paid by “after a width loss.”
   The verifier requests explicit radial propagation and wall-restriction
   margins, with a bounded-map proof from the full kernel series. This is
   a real missing specification/proof obligation, not an accepted arbitrary
   analytic-wall estimate. Restricting the conclusion is offered by the
   verifier as an alternative, but this round does NOT make that change.

The full native verdict says no additional defect was identified in the
finite-degree product map, spectral isolation, geometry, complementary
inverse, real Schur tuning, receiving-energy argument, relative aperture
transfer, radiation lower bound or passive coefficient classification.
That is useful repair guidance, **not acceptance of those portions as separate
facts**. The prescribed complete source theorem remains unverified/rejected
as written. There is no accepted subtheorem extracted from this review.

The exact-positive-h complete outer-zero-wall condition was retained and was
not counted as a gap: existence of that wall was expressly outside the source
claim. The original CB pair and general uniqueness questions remain open.
This verdict neither certifies n30 nor generalizes its collar obstruction.

## Complete request and native binding

The new packet preserves the complete original n29 packet and both unchanged
n27 carrying S/P. The clarified main statement, main proof and fully assembled
proof are frozen. All actual-source, geometry, full-complement, relative
aperture, same-root, Gram, passive-selection and analytic-norm assertions
were submitted together. No accepted predecessors were used.

- Request SHA256: efa8597dd19f3a06ec5ea690b6b463a8c0d1013e05e24d9c63edc9432b8f21c0
- Submitted and exact returned statement SHA256: ab6456367a3a3439803d71726c674ac7e8e9f2b52a25922c15e76758b798bcab
- Complete submitted proof SHA256: eb1c7ff12546715874d5ca754db9353fbd3d715439ed130198a47b401dbb5fb1
- Complete native log SHA256: aeebced18e2abbc52475ab8861c75c0f480e0309c3effab00f69c28ffab7c8d7
- Exact verification.json SHA256: e2a304dbfd3f2cc562d26f7d390e236eec49d7b8fdb7751578a1b1e4574b6f83

REQUEST_BINDING.json records exact saved-request-object equality.
TERMINAL_BINDING.json records the actual run/session receipt, empty predecessor
list, outcome and byte checks. Native verification gm_get returned a statement
byte-identical to S.md (16,647 characters), saved as RETURNED_STATEMENT.md.
The complete native run log contains the entire submitted S and P, allowing
only their terminal whitespace at the prompt delimiter. The full copied log
has 172,053 characters and is retained intact. No truncated terminal display
is represented as the whole log. The complete final verdict is separately
preserved in VERIFICATION.json, NATIVE_SUBMIT_RESULT.json and the native GM
readback. No accepted-fact getter applies because accepted=false.

## Recommendation and natural stop

Route worth continuing: **yes**, as a separately assigned integrated repair of
these exact three defects. The complete fixed-finite-l source mechanism remains
a useful candidate; the verdict identifies bounded repair obligations and
does not refute that mechanism. The analytic-wall claim requires an actual
specified target and proof, so the packet must not be called accepted after
only changing a norm subscript.

Recommended next step for main: decide and assign one coherent repair at the
complete authorized scope, preserving all carrying sources and the actual
positive-h whole-wall condition, before any later independently authorized
gate. A smaller matrix-only submission would not address this task. No such
repair or new gate is performed in this round. Toward the original equal-FF4
pair, the complete legal outer wall remains a separate unpaid problem.

