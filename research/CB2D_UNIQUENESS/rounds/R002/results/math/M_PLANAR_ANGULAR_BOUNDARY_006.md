# M / R002 / exact planar angular projection and the remaining finite boundary

RH_MODE=RETHLAS_ONLY. Complete method diagnostic for the actual M004 lift, not a new full exclusion. This records the next attempted C138/C142 comparison in its true domain. It is not a second proof of their three-dimensional theorems.

## Hypotheses and construction

Use the exact hypothetical strict nested pair, actual source functions V,H, component normalization S, coordinates z,w, a0 and holomorphic logarithm R from M_GLOBAL_LOG_LIFT_004.md. L's independent FIRST_REPORT checks that frozen statement, and its separate ISOLATED_END_ADDENDUM proves no escaping full punctured-disk end is possible. Those are scoped checks, not full-target service verification.

Set, on S,

    r=exp(R/2),
    xi=exp(-i alpha)(z-a0)/r,
    xi^(-1)=exp(i alpha)(w-conjugate(a0))/r,
    mu=(xi+xi^(-1))/2,
    beta=(xi-xi^(-1))/(2i).

These are single-valued holomorphic functions on S; r and xi are nowhere zero, and mu^2+beta^2=1. The inverse coordinate formula is

    z=a0+exp(i alpha)r(mu+i beta),
    w=conjugate(a0)+exp(-i alpha)r(mu-i beta).

The exact original plane is

    p=exp(ik d.a0) exp(ik r mu).

On the initial physical wall, R=log|z-a0|^2, so r is the positive physical distance, xi is the unit angular coordinate measured from d, and mu=d.dot(x-a0)/|x-a0|. No input direction is varied. The reflected physical phase is the inverse of p.

The planar angular quadric is Q1={(mu,beta):mu^2+beta^2=1}, which is isomorphic to C*. Its projection to mu is the finite two-sheet map xi -> (xi+xi^(-1))/2, ramified at mu=+/-1. It has no nonconstant affine isotropic ruling: an affine line on this quadric would have a direction v with v.v=0 and base point a satisfying a.v=0, a.a=1; in C2 the orthogonal complement of an isotropic v is its own span, forcing a.a=0. This directly prevents importing the two independent affine angular rulings of the C142 C3 quadric.

## The exact domain is not cylindrical

The domain inherited from the actual source is

    a0+exp(i alpha)r xi in G,
    conjugate(a0)+exp(-i alpha)r/xi in G*.

It is not (a fixed radial cut complement) x Q1. A finite angular projection does not repair this missing domain: it can preserve analyticity of a closed analytic curve only when the source set is closed in the appropriate full finite-cover domain. Here the curve may hit an actual characteristic source boundary over a finite value of mu.

For a quantitative bound, choose A with closure(D_-) contained in {|z-a0|<=A}. If |mu|<=M then the quadratic roots xi=mu+/-sqrt(mu^2-1) satisfy

    B_M^(-1)<=|xi|<=B_M, B_M=M+sqrt(M^2+1).

At any finite characteristic boundary point, at least one coordinate lies on Gamma_-, hence |r|<=A B_M. This is a true paid bound on radial boundary values over bounded angular disks. It grows with M and describes a general source-boundary locus, not a fixed real radial segment. No comparison theorem for this locus has been proved.

## Exact domain stress test, with no same-data claim

Take only the geometric model G={|z|>a}, a0=0, and C={zw=R0^2}, R0>a. Its normalization inside G x G* is

    a/R0<|xi|<R0/a, r=R0.

The logarithm R=2 log R0 is globally defined. Both ends are finite-modulus annular boundary circles, exactly the ends which remain after L's puncture exclusion. The map mu=(xi+xi^(-1))/2 sends this annulus onto the open ellipse with semiaxes

    (R0/a+a/R0)/2,  (R0/a-a/R0)/2.

To check the image, write xi=t exp(i theta): the images of the two boundary circles are the same ellipse, the unit circle maps to [-1,1], and the quadratic roots have reciprocal product. For mu inside the boundary ellipse both roots have modulus strictly between a/R0 and R0/a; for mu outside it neither root is in that interval. Thus the full projected curve is r=R0 only over this bounded ellipse. It is not closed in C_mu x C*_r: its finite boundary remains present.

This is not a physical equal-data example. It tests exactly the proposed implication from the actual product domain, global logarithm and planar finite angular cover to a complete C138/C142 cylindrical analytic curve. Those premises do not imply that conclusion.

## Attempted closure and its first unpaid line

The attempted proof was: retain both actual phases, use the exact plane exp(ik r mu), project the common-zero component to the mu plane, then apply the C138 compact-comparison envelope to force r constant. The first unpaid line is the claimed closed whole-plane curve with paid finite endpoint values. C138 adds only its zero-center ends; C142 separately pays its compact fixed real cut. The characteristic source boundary above is neither of those objects, even though its values over a bounded mu disk are bounded.

The complete source growth from I is also only on controlled logarithmic sheets. A global holomorphic R on S is a branch selection, not a uniform bound on Im R along arbitrary noncompact paths. Neither unbounded deck winding nor source-boundary approaches may be discarded in an asymptotic argument. Since Re R=log|z-a0|+log|w-conjugate(a0)| is bounded below, R maps into a half-plane; this alone gives no Liouville theorem on the generally noncompact hyperbolic surface S.

The new executable obligation is therefore an actual-source relation on the finite characteristic boundary, or an independent theorem forcing an end incompatible with the logarithm. Repeating the determinant elimination, discarding the boundary, or using the three-dimensional two-ruling formula would be false closure steps. The original target remains UNRESOLVED, with whole-problem verifier NOT_COVERED.

## Dependencies, reading and reproducibility

Use M004, L's two scoped proof files, I's complete source representation, and C138/C139 local curve proofs. C142 section 6 and the full extension criterion have been read as exact applicability diagnostics; no physical ellipsoid theorem is imported. All calculations here are the displayed algebraic coordinate identities, quadratic root bounds and the explicit annulus image. No external theorem beyond elementary holomorphic algebra is imported and no numerical evidence is used.
