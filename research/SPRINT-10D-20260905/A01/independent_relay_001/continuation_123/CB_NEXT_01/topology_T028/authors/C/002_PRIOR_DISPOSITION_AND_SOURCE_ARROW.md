# C002 — old phase route closed; exact source/continuation arrow

AUTHOR_RESEARCH / preparatory constraint for M/A/B. Original fixed k,d,p, object001 unchanged. No new result claimed merely from this reformulation.

## Disposition of C001

M read C001 in full and identified its phase-defect conclusion as OLD. The supplied exact predecessor is inputs/c107/corpus_text/7922d5eb422651b455905383744825897da0b4e5.txt, statement M75, with proof-range navigation in results/c018_topology/T026/authors/B/003_PHASE_ROUTE_REJECTION_AND_PRIOR.md. Those two files have been pointed to, not reread by C. C001 is retained unchanged as an attempted direct deduction, not extended or proposed for current acceptance. Interior simultaneous zeros, winding and all phase periods remain allowed.

## Exact fixed-wall source constraint

Let K be a compact subset of the proposed inner material D_A, with closure(D_A) strictly inside D_B. Let s_sigma be any outgoing Helmholtz potential whose entire source distribution is supported in K. It solves the homogeneous equation on the whole true candidate fluid G_A, including the entire shell between A and B. Suppose p+s_sigma vanishes on all B. Then exterior uniqueness gives

    p+s_sigma=U_B on G_B.

It also fixes the full exterior Cauchy data (0,q_B) there. If two such potentials s_sigma1,s_sigma2 both keep the whole B zero, their outgoing difference is zero on G_B. Unique continuation on connected G_A forces their difference to be zero throughout G_A, including A and the shell. Thus source changes invisible at the complete outer wall cannot repair the inner wall while ALL their support stays inside the inner material. An exterior-null source kernel is not a second physical control.

This is an exact obstruction to a proposed correction step, not an obstruction to jointly moving the real walls. It neither assumes small residual nor supplies uniform Cauchy stability. It extends the already-read T026 fixed-inner-wall cancellation to the same fixed-outer-wall continuation object; the method itself is standard and OLD.

## Which compact source arrow actually needs payment

Use the outgoing fundamental solution Phi with (Delta+k^2)Phi=-delta. If an outgoing field s on G_B admits a SINGLE-VALUED homogeneous continuation to R^3\K, then cut it off inside any open neighborhood N of K compactly contained in D_A. Take chi=0 near K and chi=1 outside N. The globally smooth field W=chi s has

    f=-(Delta+k^2)W=-[2 grad chi.grad s+(Delta chi)s]

supported in N\K. It is outgoing. The difference W-Phi*f is an entire outgoing homogeneous solution, so it is zero. Thus a finite smooth volume source in D_A is obtained from an ALREADY PAID continuation. Conversely any compact source in D_A produces precisely such a homogeneous continuation throughout G_A.

If the continuation is only known down to A with its full smooth trace, strict source clearance requires additional continuation across A. For a real-analytic A and an analytic Helmholtz field with zero A trace, local analytic boundary continuation supplies a collar; with merely smooth A this must not be silently assumed. Even for analytic walls, existence of a local collar does not pay the complete shell or a selected tiny source ball.

The construction's local source norm depends on the actual continuation and cutoff derivatives. For example ||f||_L2 <= 2||grad chi||_infty||grad s||_L2(N\K)+||Delta chi||_infty||s||_L2(N\K). There is NO bound of these interior norms by an exterior residual asserted here. This formula cannot be relabeled a uniform Cauchy stability or useful correction estimate.

## A representation trap at the outer wall

The actual physical normal density q_B obeys S_B q_B=p INSIDE D_B, while U_B=p-S_B q_B OUTSIDE D_B (the same orientation as MATH004). Evaluating the usual single-layer kernel on its inner side therefore gives p-S_B q_B=0 identically, not the auxiliary inward Cauchy germ. Its derivative has a surface jump. This piecewise zero extension contains the q_B surface source and is not a homogeneous solid continuation. A proposed generator must continue the exterior analytic function, not use the other side of the original layer potential as if it had the same Cauchy data.

## Predecessor paid in full: MATH004

FULL read: inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/MASTER_DERIVATION.md, source binding in INPUT_INCREMENT_C099_001_MATH004.json. It distinguishes

    q_B=partial_nuB U_B,
    q_tilde_B=partial_nuB U_A,
    F=U_A|B,
    q_tilde_B-q_B=Lambda_B^out F.

Only q_B lies in the historical complete-shell membership equivalence before collision. Substitution of q_tilde_B changes the detector by the mixed Dirichlet/Neumann remainder. No simple spectrum or unproved mixed nonresonance is introduced here.

## C084 regrouping and connected materials

FULL read of the exact relevant proof module II, lines178-315, in inputs/c107/corpus_text/8fc103fb6c8d8dfa0ab44803550f0ce82b436ec5.txt (original continuation_084/phase078/SUBMITTED_PROOF_REQ1.md). The rest of that combined proof was not read. The module proves admissible multi-component hybrids and connected exteriors; it does NOT generally prove connected whole materials or whole boundaries.

In current strict nesting, K=closure(D_B) is already one filled component. C084 has only the two original material choices on that component; no new wall or smaller inner source support is generated. More generally for a hypothetical CB same-data pair, each connected original material lies in a single filled component. If the two were assigned to different filled components, C084's independent choices could select the absent material in each, yielding the empty hybrid. Its proof excludes this by plane-wave nonvanishing. Therefore the filled union of a CB ambiguous pair is connected. The old multi-component reduction supplies no further CB decomposition. No replacement hybrid is used in the current candidate.

## Next physical test

For A's richer generator, identify its precise singular/source support and prove either: (i) it contains an actual full-B response with continuation throughout the intended shell, or (ii) a singularity of that actual response outside the proposed inner support prevents it. Thereafter the complete A zero wall still needs proof. No claim of a root, near-root, useful inverse, or full CB/SC coverage is made.
