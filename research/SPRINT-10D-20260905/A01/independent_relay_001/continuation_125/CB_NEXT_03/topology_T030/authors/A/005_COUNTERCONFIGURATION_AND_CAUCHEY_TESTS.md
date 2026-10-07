# A005 — tests of the actual whole-wall support relation

Evidence: AUTHOR_RESEARCH. These are explicit mathematical tests of A002/A004, not independent review, service acceptance or actual counterexample construction.

## Test1: source cancellation on a common patch

An invalid shortcut would be to deduce support(V) contains both whole walls merely because each individual qj is nonzero on every open patch. Opposite source terms can cancel on a common patch. A004 does NOT make that inference: it first assumes V=0 on an ambient neighborhood, then handles the two orientations separately. Opposite sides immediately give U1=0 on true fluid. Same sides give actual equality in one common-fluid component J, which can legally be propagated only within J before the whole-wall contact argument is applied.

Thus the proof does not require support((Delta+k^2)V) to equal Gamma1 union Gamma2. The latter stronger source-support equality is not claimed.

## Test2: exact hidden Cauchy consequence, with same orientation explicit

Let P be any nonempty common open original-wall patch with the SAME material side, in a distinct actual CB pair. Its common fluid-side collar lies in one component J of G1 intersect G2. Then

    q1|P - q2|P is not identically zero.                      (A5.1)

Proof. Both original Dirichlet traces are zero. If the same-oriented normal difference also vanished on P, the own-side difference U1-U2, zero-extended through that local patch, would be distributionally homogeneous Helmholtz. It vanishes in its artificial lower half-ball, so analyticity gives equality in the fluid collar, hence throughout J. A004 Lemma2 then makes the two complete connected boundaries and materials equal, contradiction.

The conclusion is nonzero as a distribution (equivalently as a smooth function) on the ENTIRE stated patch. It is not pointwise nonzero and has no uniform positive lower bound. For a fixed relatively compact patch with a conventional H^(-1/2) norm, its norm is positive when the difference is not identically zero there; this is not a stability estimate. At an exposed shared patch E already supplies equality, so the same proof reproduces the OLD common-wall rigidity. At a hidden shared patch it prevents silently setting the actual normal mismatch to zero.

This supporting corollary does not turn shared-wall geometries into the primary route. A002 and A004 apply to the requested intersecting/no-shared-wall focus without inserting shared walls.

## Test3: transverse critical normals

At an actual exposed transverse seam, A002 has a finite nonzero leading polynomial P_m with m>=2. Hence BOTH original first gradients vanish at the seam, while the discrepancy wedges still carry P_m at order m. This tests and rejects any attempted repair that replaces open-patch nonvanishing of qj by pointwise nonvanishing. A004 does not use the false pointwise version.

## Test4: connected support does not permit unique continuation across sources

The conditional actual tangent profile A2.1 has zero in the exposed common-fluid quadrant and nonzero in the two discrepancy wedges. Its supporting union touches at the transverse seam. Thus connectedness of a support is compatible with an exposed zero region and source-bearing internal boundaries. The PDE solved by V is inhomogeneous on the original walls; interior unique continuation is used only in each component of their complement.

No freely selected tangent polynomial has been substituted for the actual field in this test. A2.1 was derived from the hypothetical actual original-p pair. This is a consistency check of two necessary consequences, not evidence that the hypothetical pair exists.

## Test5: hidden common fluid is not erased

For any hidden H, A004 allows either V|H=0 or a nonzero analytic V|H. The support proof uses a component C of the complement of BOTH complete original walls only after checking V is nonzero there; inactive components are not included. If H is inactive, it remains an actual common-fluid component with both original fields. No boundary condition on its caps, no source deletion and no reassignment of either physical field has been made.

## Test6: assumptions supporting a common-patch clopen proof

At a limit of coincident, same-oriented patches adjacent to a fixed equality component J, the local common exterior above the two smooth graphs is connected and meets J. Therefore it lies in J, so the finite-order no-tangent-sheet lemma has actual field values on its required fibers. This is exactly the hypothesis that FAILS for the general collar-zero set in A002: at a transverse seam the surfaces are not coincident with the same normal, and the field V switches to a nonzero actual Uj on the discrepancy wedge.

Consequently the valid C_J clopen proof is not a repair of the invalid Zj clopen proof. They concern different sets and different PDE domains. This distinction is the principal stress test of A004.

## Test7: strict nesting and disjoint-boundary limitation

For strict nesting, A4.1 is still stated on both whole boundaries, but A4.2 expressly assumes Gamma1 intersects Gamma2. No intersecting-boundary conclusion was used to settle nesting. A002 also needs an exposed transverse seam. Neither author result solves the old complete shell/two-Cauchy-dataset problem. The original full-CB terminal target remains unchanged.

## Current attack status

No contradiction in the precise conditional arguments was found by these author checks. No actual original-p different pair, no construction proof and no physical counterconfiguration has been supplied. This is NOT an independent correctness verdict. The next nonautomatic mathematical obligation is a restriction strong enough to exclude or realize the coupled nonzero discrepancy, rather than another inference from connected support to source-free continuation.
