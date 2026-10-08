# C008 — final bounded AUTHOR comparison of B005

CHECKPOINT

This is an author-side mathematical reconstruction and targeted prior-scope comparison, not a final nonauthor review, verification-service verdict or priority certificate. No role, geometry variant, model request or discovery thread was created. Read the complete B source actually named `authors/B/005_FILLED_ENVELOPE_REDUCTION.md`; the initial guessed `B005_...` filename did not exist. A byte snapshot and hashes accompany this note.

## Exact object checked

D is lawful CB, S is an incident-preserving real reflection, D_0=D, D_1=S D and U_0,U_1 are their own-exterior actual coefficient-one responses. No equal-data hypothesis between these DONORS is assumed. O_infty is their unbounded common-fluid component and K=R3 minus O_infty is their filled envelope, including all hidden common-fluid components. A proposed target T is lawful CB, closure(T) subset K, and has a complete two-copy constant-cell representation on its connected own exterior, with each term available, full weak source-free seam/edge closure, full zero wall and exterior row (1,0).

The checked conclusion is: either T=D, or the distinct donors D,S D already have equal full complex far fields. This statement has a substantive envelope restriction and exactly two donors. It does not prove general CB uniqueness or exclude arbitrary hidden proportionality by itself.

## 1. Exposed donor patch: complete continuous last-exit proof

If D differs from S D, equal finite volume and smooth regular openness imply a nonempty open strict difference D intersect G_1. Otherwise D subset closure(S D), hence D subset S D by regular openness. A proper inclusion of distinct smooth regular-open sets gives an open difference of positive volume, contradicting equal volume. Choose x in that strict difference.

Because the ACTUAL G_1 is connected and open, choose a continuous path gamma:[0,1]->G_1 from x to a point outside a ball enclosing both donors. Let

    A={t in [0,1]: gamma(t) in closure(D)},  tau=max A.

A is nonempty and compact; tau<1. Its final point q=gamma(tau) is on partial D, since an interior point would keep later nearby path points in D. For every t>tau, gamma(t) belongs to G_0 intersect G_1. That entire connected path tail joins the remote free region, so it lies in O_infty. No assumption of finitely many crossings or path transversality is needed.

Since q lies strictly in G_1, choose a small smooth donor-wall ball B inside G_1 at q. Its original outward half is connected and meets the path tail arbitrarily close to q, so the whole outward half lies in O_infty. Its inward half is D and therefore lies in K. Consequently B intersect K=B intersect closure(D). Shrink to a nonempty open patch P of partial D in this ball. Its entire outward half-collar is in O_infty. This proves the claimed exposed DONOR patch even when the two-copy overlap has arbitrary hidden components.

This is the continuous-last-exit replacement proposed by M, reconstructed directly. It removes the unnecessary generic-path argument in the read B005 draft without changing the statement.

## 2. Actual target field on the unbounded donor component

The complete weak gluing hypothesis gives an analytic Helmholtz field V on G_T. The target zero wall and exterior row make it the actual same-p target response. Since closure(T) subset K, O_infty lies in G_T intersect G_0. The equality V=U_0 near infinity therefore continues on connected O_infty, and only on that component at this stage.

The field V is not identically zero on any nonempty open subset of connected G_T: otherwise it is zero near infinity, contradicting V=p+O(1/r). This observation pays the nonzero survivor coefficient below; it is not a numerical or spectral assumption.

## 3. Retention/cut dichotomy is exhaustive at P

No point of P can lie in the interior of T: every ball there contains outward points of O_infty, which are disjoint from closure(T).

If P subset closure(T), then P subset partial T. Two embedded smooth two-surfaces with this inclusion coincide on a smaller nonempty open patch; their tangent spaces have the same dimension and the local inclusion is open in surface charts. T's one-sided material must lie on the D side because the other side is O_infty. Their common outward collar belongs to O_infty and hence to the unbounded common exterior of D and T. All hypotheses of the FULL C033 exposed-component theorem hold for the pair D,T: both are actual same-p/same-output sound-soft fields, both own exteriors connected, complete boundaries smooth and connected, and the patch is actually exposed. C033 propagates it to both entire boundaries with the same material orientation. The bounded regular-open materials then coincide: T=D. No hidden donor equality was assumed.

Otherwise choose z in P outside closure(T). It is strictly in G_T. Shrink a ball B_z inside G_T intersect G_1 with its outward original-fluid half in O_infty and its inward half inside D. This inward half is genuine target fluid, but U_0 is unavailable there. The actual-cell coverage (no open region omitted) supplies a nonempty open cell portion there. On it V=gamma U_1. Gamma is nonzero by the preceding nontriviality argument.

Both V and gamma U_1 are true analytic Helmholtz solutions on all of B_z; equality extends from the cell portion to that ball. On its outward half V=U_0, giving U_0=gamma U_1 on a nonempty open subset of O_infty and hence throughout that connected component. At infinity

    (1-gamma)p=O(1/r).

Since |p|=1, gamma=1. The actual donor fields therefore agree on the far exterior and have identical ENTIRE FF4 outputs. No bounded-cell row normalization was used; the original physical source coefficient fixes gamma at infinity. No U_0 value inside D, artificial port data, erased layer, missing tail or hidden-component continuation was used.

There is no third case. A mixed partially retained patch belongs to the cut case whenever at least one point is outside the closed T. If every point is retained, the smooth common-patch case applies. Nothing about transversality of donor/target intersections is assumed in this dichotomy.

## 4. Symmetric donors

If D=S D, their fields agree by forward uniqueness and K=closure(D) because G_D is connected. An open subset of D cannot belong to G_T: neither donor is available there, so any actual cell there would have both coefficients zero and V would vanish on an open set. Thus D subset closure(T). Together with closure(T) subset closure(D), regular openness forces equality. This gives T=D and avoids treating the identical donor as a distinct matching pair.

## 5. FULL-source scope comparison

The comparison uses the complete selected originals identified below, not labels, return reports or repository-wide search:

| Full inspected proof | Actual premise and output | Relation to the checked B005 statement |
|---|---|---|
| C084 phase078 R3 STATEMENT_v2 / PROOF_v2, blobs 2b0beb34bd05dae4481bd5791b2b28fe9f5b3cd3 / 4173df8de8edbb183eadc957faa8c5c30aef32c3 | Begins with an ACTUAL equal-data pair; selects complete material components in separated filled components, preserves every old hidden pocket and source, reduces to one active filled component with actual background retained | Does not state arbitrary initially unmatched reflected donors plus an envelope-contained represented CB target implies original target or donor matching. Its equal-data donor premise is different. Filled-envelope topology and complete-source gluing are old ingredients. |
| C033 COMPLETE as carried in T030/candidate002/dependencies, additionally fully read in this comparison; same complete selected assertions/proof previously read in C076/C077 | For two actual same-data obstacles, an already exposed common open patch propagates to entire shared boundary components; with connected boundaries it gives equality of the materials | Directly supplies the retained-patch arm for D,T. It does not itself supply the unmatched donor's exposed patch, the envelope-driven retention/cut dichotomy, or the single-survivor conclusion relating D to S D. The combination in sections1-3 is additional deduction, not a replacement of C033's hypotheses. |
| C066 phase060 S/P, blobs 94496158cc3b37a681796a2e54af38f1a2a32552 / 05df21c805bff63afbc98b46972a194b0f0a21ed, including full C065 appendix | Whole rotational zero chamber forces an exact finite angular annihilator; safe angular continuation fills ONE separated off-axis ball with full Cauchy/source matching and identifies the physical background field; yields a restricted exclusion | Does not state the arbitrary reflected-donor envelope implication. Its finite angular, one-ball, rotation and nesting hypotheses are not used in B005. Genuine full-source filling and physical identification are old tools. |

Within THESE fully inspected proofs, no statement of the exact unmatched-donor/envelope-target alternative was found. This is a targeted textual/scope result, not a claim that the conclusion is independent of those tools: it is a direct combination/corollary of their standard physical continuation and C033 rigidity with the exposed-patch geometry. Other C084 lanes and the wider corpus were not audited for this assertion. Worldwide and corpus-firstness are UNKNOWN. No priority certification is given.

## 6. Author conclusion, exact limits and preserved screens

I found no unsupported carrying step in the displayed implication after the continuous-last-closed-contact proof is used. This remains an AUTHOR reconstruction of the exact scoped candidate, not independent final acceptance. Its gain relative to the inspected statements is the printed unmatched-two-donor, filled-envelope target alternative; its mathematical ingredients are old and explicit. Whether M selects it as a carrying stage result is a separate decision.

The first unproved extension is removal of the two-copy filled-envelope restriction: the proof does not settle an actual target protruding into O_infty or a cut with several genuinely available survivor fields. This is one extension boundary, not an all-class failure claim. General lawful source-normal construction remains open.

A003's tangent-secondary-sheet screen remains OLD_APPLICATION exactly as independently reconstructed in C006; A003 is preserved and no spherical-mode theorem was added. C003/C004 and C007 remain old-method calibrations. No new geometry variant was explored for this comparison.

Reproduce by the bound B005 input, this note's steps1-4, and the FULL sources above with READ_SCOPE.json plus FINAL_SCOPE_BINDING.json. Proof service, independent nonauthor review, Lean: NOT_SUBMITTED. Only authors/C was written. No owned requests or descendants remain; C returns normally.
