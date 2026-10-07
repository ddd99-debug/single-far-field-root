# B010 — final hidden same-side source test and repaired global notation

AUTHOR_RESEARCH. Final requested follow-through on ROOT_STEER_001, ROOT_STEER_002 and M006, all FULL read. This is a completed independent author derivation/scope assessment, not nonauthor acceptance. No new geometry or further finite-jet/norm variant is introduced.

## Exact original object and orientation

Fix k>0, d in S2 and the SAME coefficient-one p=exp(ik d.x). Both nonempty bounded one-sided smooth materials D_j, their ENTIRE boundaries Gamma_j, and their complete own exteriors G_j are connected. U_j=p+s_j is the actual sound-soft solution on its whole G_j, zero on every own wall point, with only s_j outgoing. Retain the original full-complex-same-data hypothesis. The mathematical own-material extensions are W_j; V=W1-W2 is compact and H1_loc. The original source convention is

    L W_j=q_j delta_Gamma_j,
    L V=q1 delta_Gamma1-q2 delta_Gamma2,
    q_j=partial_nuj U_j,   nu_j solid-to-fluid.

These are the two actual whole-source datasets, not selected interface loads. All spherical outgoing modes and the original fixed source are retained.

## 1. Same-side common open patch, including a hidden patch

Let P be a nonempty common relatively open wall patch with the SAME material side, and let nu=nu1=nu2. Shrink the ambient chart so that no other sheet is present. On its common fluid half-neighborhood V=U1-U2; on its common solid half-neighborhood V=0. The complete local traces and source are

    gamma_P V=0,
    partial_nu V|fluid=q1-q2,
    L V=(q1-q2)delta_P.

Suppose q1-q2 is IDENTICALLY zero on a nonempty open subpatch. Localizing strictly inside it removes the entire distributional source in that chart. Hence V is a weak homogeneous Helmholtz solution across the smooth wall. Interior regularity and analyticity apply to V itself; its open solid-side zero set forces V=0 throughout a smaller ball. This mathematical zero-extension argument evaluates neither original physical field inside its own solid.

There is now an ACTUAL nonempty common-fluid collar on which U1=U2. It belongs to one specific connected common-fluid component J, and ordinary interior continuation gives equality on that J. J is allowed to be bounded. This is a NEWLY DERIVED equality from the assumed relative-source cancellation; it is not an inference that far-field equality propagates to all hidden components.

## 2. Why that known equality component propagates the shared patch

Let C_J be the set of points where the walls coincide locally with the same material side and a common exterior half-neighborhood lies in this SAME J. It is nonempty and open in each whole Gamma_j. At a limit point its normals agree by continuity. Write the walls locally as z=f1(s), z=f2(s), with material below. The common upper region z>max(f1,f2), below a fixed common height, is connected and meets J. Thus all of that local common upper region is in J and has actual equality.

If f2>f1 on an open set accumulating at the limit point, U1 vanishes both on its own wall and on the second sheet reached by actual G1 fluid segments. The complete old C033 tangent-second-zero-sheet lemma forbids this. If f1>f2, interchange the fields and use actual G2 segments. These are both signs, not continuation through an opponent solid. Therefore the two graphs agree locally and the limit point belongs to C_J.

So C_J is also closed in both ENTIRE original boundaries. Their connectedness gives Gamma1=Gamma2 with the same material sides. The connected original material and exterior identify the same bounded side, hence D1=D2.

The conclusion for a DISTINCT actual CB pair is therefore exact:

    q1-q2 cannot vanish identically on ANY nonempty open
    same-side common-wall subpatch, including one facing hidden J.

This is open-patch non-silence, NOT pointwise nonvanishing or a quantitative lower bound. This argument does not prove that an arbitrary hidden J has equal fields. It only reconstructs what follows if local SAME-SIDE relative-source cancellation first supplies that equality.

## 3. Opposite material sides are not covered by that contradiction

If nu2=-nu1 on a common open patch, the two solids occupy opposite sides of the chart and there is NO common fluid half-neighborhood. Fix nu=nu1 toward G1. Then

    V=U1 on the G1 side,
    V=-U2 on the G2 side,
    gamma V=0,
    (partial_nu V)_G1-(partial_nu V)_G2=q1-q2.

If q1=q2 on that patch, the source difference disappears locally, but neither side is an open zero set: the actual U_j is nonzero on every interior open subset of connected G_j by its original-plane asymptotics. Thus V can be a nonzero homogeneous continuation across the patch. This sentence describes the consequence IF the stated actual cancellation occurs; it does not claim an actual matched pair realizing it.

The same-side contradiction has lost its essential zero solid side and cannot be transplanted. In particular all-wall inclusion in support(V) must NOT be strengthened to equality with support(LV) in the full class. In the no-common-open-wall subclass, B006 proves the stronger source-support equality separately; that subclass result is not globalized.

## 4. M004 global object, with the exact repair retained

The globally defined mathematical scattered extension is

    sigma_j=W_j-p,
    L sigma_j=q_j delta_Gamma_j.

It equals the physical s_j only on G_j and equals -p inside D_j. A whole-source separated compact piece V_A can be compared globally with sigma1: V_A-sigma1 is an entire homogeneous outgoing H1_loc field. Complete regular/outgoing spherical uniqueness makes it zero. Only after restricting to G1 does compactness give that the PHYSICAL s1 vanishes, contradicting |p|=1 on the whole Gamma1.

This is the selected clean whole-source proof. B008 already used the corrected mathematical extension explicitly; B009 is preserved only as an alternative disjoint-wall/prior-applicability check, not a replacement of M004's selected route. No original M004 draft bytes are changed or granted inherited acceptance after repair.

## 5. Exact prior scope checked before credit

FULL exact C097 E: results/c018_topology/T002/lead/E_STATEMENT.md and E_PROOF.md. The statement requires a same-side common outward collar accessible from the UNBOUNDED common-fluid component G_infinity. It explicitly excludes a patch adjacent only to a bounded common component. Its proof handles both graph signs using true-fluid segments and a connected common-height region. It cannot be cited by its printed statement for an arbitrary hidden patch.

The present hidden-patch argument instead FIRST derives equality on its particular J, then repeats the old local common-height/tangent-sheet mechanism using the complete self-contained C033 finite-boundary-order proof. This is an accurately enlarged SCOPE of the same proof mechanism, not a new proof method or general hidden-equality theorem. The external GL86 dependency printed in C097 E was not independently retrieved/read by this role and is NOT imported: the FULL C033 proof supplies the boundary lemma used here.

FULL C088 R2 keeps both actual normal/trace datasets, including hidden components, and identifies actual substitution with the compact physical difference. It neither permits free source choice nor promotes a zero component pairing to the whole optical theorem. FULL C084 gives the earlier cutoff/no-commutator mechanism and actual-p empty-hybrid obstruction. B008 specifies why its K-localization already has only endpoint choices for connected original materials.

The appropriate contribution description is: scoped whole-wall/support refinement, with a same-side hidden common-patch source test. No new original-p uniqueness coverage, pair, controlled near-root, positive-width support bridge, connected interior, legal internal C084 regrouping, or source-range incompatibility has been established.

## 6. Tested next bridge and author outcome

B006 shows that in the primary no-shared-open-wall setting, every complete physical aperture match already has all-wall non-silence. B007 derives both hidden cross Cauchy pairings and shows the full energy condition agrees identically with the complete pocket eigen-equations; no sign is added. B008 shows source support cannot be cut through a nonzero harmonic bridge without commutator sources, and that old C084 never authorizes such a cut. These are concrete tested bridge failures, not an asserted impossibility of the original construction.

First open arrow: obtain a nonautomatic actual-p incompatibility of, or a construction of, the complete resonant two-wall/hidden-fluid matching system. The support refinement does not supply that arrow.

All visible author steers from the initial assignment through the final steer, and ROOT_STEER_001/002, have now been considered. No queued author follow-through remains after this file and the final packet. No owned in-flight role, tool request, child or service job remains. M alone observes completion and closes this author; this author does not self-close or end the main stage. Main proof adjudication and any new nonauthor review remain M's work.
