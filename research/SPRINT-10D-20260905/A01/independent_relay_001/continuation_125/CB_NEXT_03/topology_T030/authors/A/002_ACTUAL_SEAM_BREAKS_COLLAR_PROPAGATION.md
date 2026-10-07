# A002 — an actual exposed transverse seam prevents collar-zero propagation

Evidence: AUTHOR_RESEARCH. Conditional on the SAME hypothetical actual lawful original-p pair; this does not construct such a pair. The conclusion concerns a proposed proof step, not falsity of CB uniqueness. No free density, auxiliary source, arbitrary Helmholtz germ, generic perturbation or pointwise q bound is used.

## Exact claim and hypotheses

Let the original complete pair and E be as in OBJECT_AND_SCOPE. Let z belong to Gamma1 intersect Gamma2 intersect boundary(E), and suppose nu1(z) and nu2(z) are not parallel. Define the following subset of the ENTIRE original Gamma1:

    Z1 = { x in Gamma1 : some open neighborhood B of x satisfies
                         V=0 on B intersect G1 },
    V = zero_extension(U1)-zero_extension(U2).

Then z belongs to closure_Gamma1(Z1) but z does NOT belong to Z1. Thus Z1 is not relatively closed whenever an exposed transverse seam exists. The symmetric assertion holds for Gamma2.

This is a sharply located failure of the exact clopen propagation proposed in M001. It does not merely say that its closedness proof is unavailable: for the conditional actual transverse configuration, closedness is false.

## Proof from actual fields and true domains

Take local smooth defining functions a,b with Gj={a>0},{b>0}, respectively, and independent differentials at z. Add a coordinate t along the intersection. In a sufficiently small rectangular (a,b,t) chart, the local common fluid is the connected quadrant a>0,b>0. Because z is exposed, that quadrant meets E and hence is wholly in E. No hidden common-fluid component occurs in this particular local quadrant.

On Gamma1 the open half-patch a=0,b>0 consists of exposed points away from Gamma2. Each such point has a smaller neighborhood in G2 whose entire G1 side belongs to E. Since U1=U2 in E, this half-patch belongs to Z1 and approaches z.

Every neighborhood of z also contains a nonempty open quadrant a>0,b<0. It is true fluid G1 inside material D2. On that quadrant V=U1. The ACTUAL U1 cannot vanish on any nonempty open subset of connected G1: interior analyticity would imply U1=0 throughout G1, contrary to its original coefficient-one plane plus outgoing asymptotics. Explicitly along x=(2*pi*N/k)d, U1(x)=1+O(1/N), so even Re U1 is nontrivial. Thus no neighborhood B of z can have V=0 on B intersect G1. Hence z is not in Z1.

No field U2 is evaluated inside D2; W2 is zero there solely by the mathematical extension convention. The obstruction is exactly the actual source-bearing change of domain, not a missing edge term or hidden fluid deletion. Boundary connectedness cannot turn this demonstrably nonclosed set into a clopen set.

## Finite-jet refinement: exact tangent profile of the same physical defect

The complete finite-boundary-order lemma and exposed-contact proof have been read in `inputs/continuation_076/phase070/dependencies/C033.md`. Its assumptions are: a nonzero real Helmholtz solution on one side of a smooth graph, smooth to that graph and zero on it. It proves finite boundary vanishing order by a harmonic lift and a signed boundary-frequency estimate; it assumes neither analytic boundary nor a positive normal derivative. The full proof, including the sign of its boundary term, is present in that file. It is used as a stated local dependency, not as an accepted-verdict premise.

Apply it to Re U1 at z. Equality on E and continuity of every own-side derivative to z identify all jets of Re U1 and Re U2 there. Let m be the least nonzero common order and P_m its real homogeneous Taylor polynomial. Then m>=2, Delta P_m=0, and P_m vanishes on both distinct tangent planes. The inequality m>=2 follows because a nonzero linear form cannot vanish on two distinct planes. These statements concern the actual common jet, not an independently selected polynomial.

Put A(y)=nu1(z).y and B(y)=nu2(z).y. On compact subsets of any of the four open tangent wedges, as r decreases to zero,

    r^(-m) Re V(z+r*y)
        -> P_m(y) [ 1_{A(y)>0} - 1_{B(y)>0} ].       (A2.1)

This follows by own-side Taylor expansion: Re Wj is Re Uj on its true fluid and exactly zero in its own material. The chart errors are O(r^2) in the defining surfaces, and away from their tangent planes the signs stabilize. No assertion about a Helmholtz extension through either solid is needed.

The limit vanishes in the exposed common-fluid wedge A>0,B>0 and in common material A<0,B<0. It equals P_m in A>0,B<0 and -P_m in A<0,B>0. Since a nonzero polynomial cannot vanish on an open wedge, both discrepancy wedges carry a nonzero tangent defect. In particular the first normal derivative vanishes at the seam (m>=2), but this does not remove the defect at its finite higher order.

With surface delta normalized by Euclidean area and A,B chosen as unit-normal forms, the homogeneous distribution has

    Delta ( P_m 1_{A>0} - P_m 1_{B>0} )
      = (partial_nu1 P_m) delta_{A=0}
        - (partial_nu2 P_m) delta_{B=0}.             (A2.2)

To check the sign, use zero plane trace, integrate each zero extension over its positive halfspace, and note that its outward domain normal is -nuj. Each summand is handled separately, so no line delta at A=B=0 appears. This is the tangent version of the actual full source equation; the finite-jet conclusion is not inferred from an arbitrary nonradiating source.

## Whole-boundary implication and first unsupported arrow

The set Z1 is defined globally on the original connected Gamma1. The theorem locates an exact failure point for trying to propagate its nonempty exposed portion around that entire wall. It is stronger than the purely topological observation that another field ceases to be defined: even under all actual same-p assumptions, a permitted exposed transverse seam makes the proposed closedness conclusion false.

First unsupported arrow for THIS propagation route: prove that the lawful original-p CB assumptions forbid every exposed transverse seam. The read C033 theorem supplies only finite closed seam curves with constant rational angle, not their exclusion. It uses no CB connectedness in that transverse conclusion. No current derivation here excludes them. If they were excluded, strictly nested and other no-seam configurations would still need separate analysis; seam exclusion alone is not CB uniqueness.

## Prior comparison, limitations and reproduction

The local quadrant description, finite jets and rational-angle constraint are already in the complete C033 exposed-contact proof. The present item applies them to the exact M001 global collar-zero set and displays its false closedness at any such seam. This is an AUTHOR diagnostic, with no claimed whole-corpus/world novelty or new protected uniqueness subclass. It is neither a topology-only counterexample nor a realized physical counterexample.

Reproduce the first proof using the chart, the two true-domain identities for V and interior unique continuation; the jet refinement additionally uses the complete stated finite-order lemma. Trace norms are H^(1/2) and normal norms H^(-1/2) on compact smooth patches; all fields are actually C-infinity up to their own wall here. No estimate uniform in changing geometry, modes, contact order or normal size is asserted. All angular modes and the complete original source are retained.
