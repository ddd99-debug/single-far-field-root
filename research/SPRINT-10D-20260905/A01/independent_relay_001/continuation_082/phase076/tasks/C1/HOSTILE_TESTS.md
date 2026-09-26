# C1 hostile tests, physical premises and rejected extensions

## H1. Actual complete physical response can have an isolated zero with positive curvature

Take any nonempty original admissible obstacle D and any nonzero vector e. Compare the ACTUAL fields of D and D+t e for the SAME original coefficient-one plane, k,d, all observation directions, and outgoing scattered parts. Translation preserves smoothness, connected exterior and every whole wall. The exact physical covariance is

    Delta F_t(theta)=(exp(ik t(d-theta).e)-1)F_D(theta).

F_D is not identically zero: otherwise Rellich makes the scattered field zero and the nowhere-zero plane would have zero trace on boundary(D), impossible. The linear factor (d-theta).e is nonzero on an open dense subset of S2. Continuity therefore gives

    J(t)=||Delta F_t||²,
    J(0)=J'(0)=0,
    J''(0)=2k² integral ((d-theta).e)² |F_D(theta)|² >0.

For every nonzero t, the phase factor cannot equal one on a nonempty observation-angle open set. Thus Delta F_t is nonzero. This is an exact full-angle, all-wall, unit-plane/outgoing physical test; there is no mode truncation or numerical residual.

Scope: at the zero t=0 the two obstacles coincide. The test refutes only the proposed general inference “an isolated positive-curvature zero of an actual full physical residual is impossible.” It is NOT an exact distinct same-data pair and does not refute any theorem whose zero is explicitly required to be off the diagonal. No original counterpair was found.

## H2. An individual frequency derivative is not a homogeneous outgoing Helmholtz field

For any nonempty original obstacle, write s=e^(ikr)[F(theta)/r+G(theta)/r²+O(r^-3)]. Actual smooth parameter dependence and the complete outgoing kernel expansion give

    partial_k s = e^(ikr)[i F+(partial_k F+i G)/r+O(r^-2)],
    (Delta+k²)partial_k s=-2k s.

Since F is nonzero, this is not O(1/r) and is not homogeneous. It cannot be passed into the homogeneous Rellich theorem as a scattered Helmholtz field. However, its DIFFERENTIAL Sommerfeld expression can still tend to zero: (partial_r-ik) of the constant-amplitude e^(ikr)iF term is zero, and the remaining derivative is O(r^-2). The previous draft incorrectly claimed a nonzero leading Sommerfeld residual by dropping the derivative of the old O(r^-2) outgoing remainder; HOSTILE_TESTS_REJECTED_V1.md preserves that complete rejected attempt. The repaired calculation retains G and the cancelling terms. The difference derivative used in PROOF.md is homogeneous and has a genuine O(1/r) outgoing far field because the complete base scattered difference vanishes. This is the required distinction.

## H3. Exact indefinite affine interior branch; physical audit rejects its promotion

This is an AUXILIARY interior computation, not an original obstacle pair. Let Omega=(0,pi)^3, k0=sqrt(6),

    u=sin(2x)sin(y)sin(z),
    v=sin(x)sin(2y)sin(z),     U=u+i v.

Both vanish on every face and solve (Delta+6)U=0. For S=diag(1,1,-5),

    S:Hess u=(-4-1+5)u=0,
    S:Hess v=(-1-4+5)v=0.

Thus ALL eigenfunction Fredholm tests vanish, not just a two-phase projection. There is an exact nonlinear affine interior branch: set a>sqrt(5/6), c=(6-5/a²)^(-1/2), use the box (0,pi a)^2 times (0,pi c), and replace x,y,z by x/a,y/a,z/c in u,v. Its frequency remains sqrt(6), since 5/a²+1/c²=6, and c'(1)=-5. The supplied standard-library script checks the complete cube eigenvalue index set and exact rational squared-side identities.

Hostile physical audit: the box has corners, no actual exterior obstacle solution has been constructed, and the continued U is a finite standing-wave sum. It cannot equal the original plane plus an outgoing entire correction: if it did on all space, their difference would be an entire outgoing homogeneous Helmholtz field and would be zero by the energy/Rellich argument, whereas U has whole zero faces and the plane has no zero. No smoothing or free incident loading is proposed as a repair. This example only defeats the algebraic attempt to turn the interior affine constraints into a prohibition of every indefinite strain. It supplies neither an actual global exterior bounded component nor a second legal zero wall.

For an auxiliary test at the original prescribed k, replace x by k x/sqrt(6) in the entire formula and scale each box by sqrt(6)/k. The chain rule gives (Delta_x+k²)U(k x/sqrt(6))=0 exactly, preserving every zero face and the affine strain ratios. No rotation is needed and d remains arbitrary. The same entire-outgoing uniqueness argument still excludes the original coefficient-one plane for every d. Thus changing k is not the reason the physical realization fails; the whole exterior illumination/radiation and smooth-obstacle obligations are absent.

## H4. Failed repairs preserved

1. Finite-dimensional interior Cauchy data do not by dimension counting exclude one prescribed incoming vector. No regularity conversion from an atomic plane to an L2 angular density was proved. This initial route was abandoned without a physical theorem.
2. Basic frequency transversality duplicates phase030 in the nested case and is being generalized separately by A3. C1 keeps only the response-range, finite-jet quotient, common-similarity and affine-correction follow-through as its assigned output.
3. Replacing exact response range by its closure is unjustified. Compactness proves positive separation from each bounded control ball, not from the unrestricted range.
4. Turning (A4) into a bound on normal wall speeds requires a controlled trace extension on the ACTUAL possibly rough comparison geometry. No uniform estimate or contradiction was obtained.
5. The optional installed-package probe found no sympy module. No installation or alternate interpreter was attempted; the exact test uses Python standard-library fractions only.
