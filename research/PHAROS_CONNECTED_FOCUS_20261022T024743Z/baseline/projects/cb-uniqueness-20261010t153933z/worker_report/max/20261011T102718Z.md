# max controlled round9 — accepted lifting theorem and full transpose endpoint

Report timestamp: 2026-10-11T10:27:18Z, from the actual clock.
Execution backend: PHAROS. Same project cb-uniqueness-20261010t153933z,
stage20261011T061631Z and existing Goal/thread.
Original absolute stop: 2026-10-11T14:21:05.888300+00:00.
Shutdown reserve: 2026-10-11T14:18:05.888300+00:00.

The assigned round is naturally complete. The ENTIRE frozen round8
candidate was submitted once and accepted as fact **9777c4cd61c4e2fd**,
with sole predecessor **ccec61f8b1a236b2**. There was no mathematical
revision, repair, second submission, helper or extra candidate call.

The separate full-transpose investigation is an **UNVERIFIED AUTHOR
DERIVATION**, not part of that accepted fact. It retains both transpose
equations, identifies a nonzero mixed-radiation term on actual real
controls, and does not prove or refute proper-critical-support transpose
injectivity. General N/X/CB/SC remain OPEN.

**The sole verifier turn is explicitly RELEASED back to main.**
The one call has completed; no submission or helper is in flight and
this worker holds no verifier slot. No automatic extra round, stage,
Goal or actor is launched.

## 1. Exact accepted result and native evidence

The whole round8 statement/proof was accepted, including:

* analytic outer-wall and actual-source traces under the original
  strict-N hypotheses, without an added analytic-wall assumption;
* the exact closed smooth-lifting domain, fixed contour estimates,
  distinct full L2 domain, and all-order actual-source divisor moments;
* strict radiation of every nonzero surface distribution with proper
  closed support on the connected original outer wall;
* the backward angular zero, complete-shell correction invariance,
  retained rigid motions and full-support physical nonradiating mode.

The theorem does not assert automatic phase-compatible lifting,
eliminate all radiating adjoints, or exclude an original matching pair.

Native binding:

    fact_id: 9777c4cd61c4e2fd
    predecessor: ccec61f8b1a236b2
    auto verification finding: 0d2ed75aa3ea9586
    verdict: correct
    critical_errors: []
    gaps: []
    repair_hints: ""
    accepted: true
    write_error: absent
    run: 20261011T101025Z_958fb82ef56f
    session: 01a12a71-3c75-7f43-a4dd-30f483b20bbf
    started: 2026-10-11T10:10:25.562186+00:00
    native verifier: gpt-6-astra, reasoning max
    reported Codex CLI: v0.155.0

This is actual native verification, not formalization or expert-final
review. The author's audit and exposed main/operator notes are not
fresh nonauthor reconstructions. No claim about a newly determined
Pharos package version is made.

The frozen hashes remained exactly:

    statement 958fb82ef56ffbff893f67ae0c44ac675b3d4ec1e8fe1c80bfbe71477d1c6b70
    proof     f5dddbe89bbb19013ab1aec944e02abdad7dc8b9c94ae51707aabb11f4a705a1
    payload   8991ff6fe06ea88aea996d04eebf7ba915997bd834ae7b43341d75501f130bc7

The payload was sent with raw statement/proof strings, including their
terminal LF, and both nonempty external reference entries unchanged.
The full fact_get proof was retrieved and compared. The native reader
removes exactly ONE terminal LF from each mathematical string; there is
no other change. External-reference values and array order match exactly;
only object property ordering differs in metadata serialization.

The complete raw native log is preserved, 710668 bytes, SHA256
d6820c48f0e21903d89511bb4f8c45e0e27b79b396b4c9538e6fc2d6a6b66be6.
Its command, actual run/session identifiers and exact submitted statement
and proof are bound in READBACK_COMPARISON_v1.json. Full raw log, verdict
JSON and graph-record copies were compared byte for byte. All required
checks pass. No service, approval or write error occurred.

The historical round8 UNVERIFIED/no-turn headers were deliberately
preserved as part of the frozen exact payload. This receipt governs its
new verified status; no accepted text was silently edited.

## 2. Full transpose calculation with the prescribed source retained

Final author file:
stages/20261011T061631Z/results/max/round9/FULL_TRANSPOSE_DERIVATION_v2.md.
Its initial version and explicit v1-to-v2 diff are retained. The v2
addition cites the newly accepted fact; it does not modify that fact.

Let U be the actual fixed unit-plane total field, q and r its material
normal derivatives on the original inner and outer walls. For a complex
surface distribution lambda supported on a proper closed critical set,
put

    Z_lambda=G[bar(lambda)],
    s_lambda=partial_nu_- Z_lambda,
    K_lambda=Re(q s_lambda),
    C_lambda=Re(r bar(lambda)).

Both equations K_lambda=0 and C_lambda=0 are imposed. The first means
annihilation against every REAL inner speed with its actual source -hq.
The second remains distributional; zero-set support is not a substitute.

The mixed compact-vector-field Green identity was carried through:

    Re<Z_lambda,[L,X·grad]U>
       =integral_Gamma_- (X·nu_-) K_lambda
          -<C_lambda,X·nu_+>.

Thus the real mixed stress of U and Z is divergence-free when both
equations hold. This is bilinear in two different fields and supplies
no positive self-energy of Z. Its actual inner collar defect is

    Re(U Z_lambda)=-(t^4/3) j_q·grad mu+O(t^5),

on q!=0, where s_lambda=i mu bar(q), mu real and
j_q=Im(bar(q)grad q). Global division by q is not assumed.

More decisively, for EVERY real smooth physical h the complete conjugated
Green identity is

    <bar(lambda),bar(Vh)> + integral h bar(q)s_lambda
       =-(ik/(8 pi²)) integral_S² F_lambda bar(F_vh).          (A)

All sources and the outgoing/incoming sphere Wronskian are retained.
The transpose kills Re(qs_lambda), not Re(bar(q)s_lambda).
Its outer equation likewise does not remove the conjugated outer
trace term. The mixed radiation in (A) has no fixed sign.

There is a concrete actual-source nonvanishing refinement. Let
c_k=k/(16 pi²), H=Im G, and define the smooth field

    R_lambda(z)=<lambda(x),H(z,x)>.

The new accepted radiation identity and its symmetry yield

    ell_lambda(R_lambda|Gamma_+)=c_k||F_lambda||²>0,

for every nonzero proper-support lambda. For the same actual shape
controls the full source identity is

    c_k integral_S² F_lambda bar(F_vh)
       =-integral_Gamma_- h bar(q) partial_nu_- bar(R_lambda). (B)

For any nonempty open inner patch, this COMPLEX functional is not zero
on all real controls supported there. Otherwise the smooth kernel in
(B) would be zero, q!=0 on a smaller patch, and R_lambda would have zero
Cauchy data there. Connected continuation would give R_lambda=0, contrary
to its strictly positive pairing. Thus at least one real component of
the mixed radiation is nonzero and takes both signs under h and -h.

This is an author proof using the actual q and two accepted predecessors.
It does not replace h by an arbitrary complex boundary datum or introduce
an additional physical incident measurement. It is not separately
native-verified under this round's one-candidate allocation.

## 3. The precise missing arrow

The smooth field that detects positive self-radiation is exactly

    R_lambda=(Z_bar(lambda)-bar(Z_lambda))/(2i).

Its incoming FF4 amplitude is i bar(F_lambda)/2. Its zero inner trace
does NOT make it the outgoing h=0 shape field.

In full form, for every real h,g,

    ell_lambda(R_lambda|Gamma_+ + Vh + rg)
       =c_k||F_lambda||² -integral h K_lambda+<C_lambda,g>.     (C)

Under BOTH transpose equations the right side is the positive radiation
norm, not zero. To use it to eliminate lambda one still needs a genuine
source/range statement placing this trace in closure Ran B, or another
source-specific identity cancelling (A). Neither has been established.

Conditionally on a nonzero such annihilator, (C) instead yields a positive
C^N distance of the explicit smooth radiation trace from Ran B, where N
is any finite distributional order controlling ell_lambda. This is a
conditional control-range obstruction, not a physical counterpair.

Even the point-mass sector requires an unproved actual rank statement:
at r(x0)=0, lambda=c delta_x0 is a full annihilator exactly when the real
map h->v_h(x0) has rank one rather than two. Fact ccec gives rank at least
one and generic rank two in the fluid, not rank two at every critical
target. The inner transpose is a genuine additional condition: choose an
actual control with nonzero value at x0 and c equal to that value to obtain
a point test whose inner kernel is NOT zero.

Therefore the original assertion

    proper critical support + K_lambda=C_lambda=0 => lambda=0

is **UNPROVED, not refuted**. The checked failure concerns the proposed
energy/phase-transfer method. No nonzero full-transpose multiplier at an
actual pair has been constructed.

The automatic lifting inclusion for H0=closure_L2(ker A intersect C-infinity)
has a different quantifier from K_lambda=0 on all real speeds and remains
open as well. A separate original-pair global consumer is still required.
Nothing removes the prescribed-source exceptional mode of
fact2abf707933a28273, integrates a tangent path, or settles general N.

## 4. Published findings, sources and archive

Global memory:

* 786001abdfe3298c — exact candidate audit and submission scope.
* 547d150c41bb0253 — full-transpose plan with both actual equations.
* 0d2ed75aa3ea9586 — automatic native correct verdict.
* eaedc38d17c87b16 — accepted fact and completed native binding/readback.
* a383f252c576e4e6 — initial unverified transpose derivation.
* 2e0327aef25eee85 — final v2 full derivation, including (B).
* b2f1f983b7dca4d5 — specific mixed-energy/incoming-field method dead end.

Round9's audit rechecked the full candidate, ccec's entire proof, current
2abf scope, all current binding companions and relevant midrun steering,
and exposed MAIN_11/operator primitive notes. The Malgrange III definitions
and3.1/3.6--3.10 carrying proofs were reopened in the original local text;
Hunter2.7/2.9/2.10 and proofs were newly read in the original author PDF.
The A.3 bibliographic correction is retained. C055's original prior read
is inherited and its needed argument is internally reproduced.

Round8's Hunter local archive attempt failed with curl exit35
SSL_ERROR_SYSCALL; that failure remains disclosed. Original browser
reading succeeded; no new successful local Hunter archive hash is claimed.
The native verifier independently checked the carrying originals too.

All new material is under the assigned stage results/max/round9/ and
round9_verify/. Exact payload, both mathematical texts, external references,
receipt, full fact_get response, graph metadata, verdict and complete raw
native log are preserved. READBACK_CHECK.mjs performs ONLY text/hash
bookkeeping. No mathematical computation, helper, changed model, Git action,
outward message, physical construction or extra native candidate was run.
Remote publication/readback belongs to main/ops; it is not claimed here.

## 5. Continue assessment and handoff

Route worth continuing: **uncertain** for general N.

The complete lifting/proper-support theorem is now a verified reusable
fact and should not be redescribed or re-submitted. Repeating support
positivity, shell corrections or mixed stress alone will not pay the
displayed conjugation/incoming term.

A meaningful follow-up must add original-source information: for example,
prove the actual critical-point real rank-two statement, or prove a range
restriction that consumes the explicit radiation trace in (C). Either
still needs an original-pair consumer. The actual patch identity (B)
provides a test for any proposed cancellation: a nonzero proper-support
probe cannot be complex-orthogonal to every real physical patch control.

This controlled round is complete and the sole submission turn is
RELEASED. There is no call/helper in flight and no automatic continuation.

