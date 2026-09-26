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

## H2. An individual frequency derivative is not outgoing

For any nonempty original obstacle, write s=e^(ikr)F(theta)/r+O(r^-2). Actual smooth parameter dependence and the outgoing kernel expansion give

    partial_k s = i e^(ikr)F(theta)+e^(ikr)partial_k F(theta)/r+O(r^-1),
    r(partial_r-ik)partial_k s = i e^(ikr)F(theta)+O(r^-1).

The second formula is most safely obtained by differentiating (partial_r-ik)s=O(r^-2): the extra term is i s, while differentiation of the outgoing e^(ikr) remainder contributes O(r^-1) before the cancellation of its leading i phase term; equivalently use the complete next asymptotic coefficient and observe the same leading limit. Since F is nonzero, the derivative fails the homogeneous outgoing Sommerfeld condition. The difference derivative used in PROOF.md is outgoing because the complete base scattered difference vanishes, removing this term. This test prevents applying Rellich prematurely to a single parameter derivative.

## H3. Exact indefinite affine interior branch; physical audit rejects its promotion

This is an AUXILIARY interior computation, not an original obstacle pair. Let Omega=(0,pi)^3, k0=sqrt(6),

    u=sin(2x)sin(y)sin(z),
    v=sin(x)sin(2y)sin(z),     U=u+i v.

Both vanish on every face and solve (Delta+6)U=0. For S=diag(1,1,-5),

    S:Hess u=(-4-1+5)u=0,
    S:Hess v=(-1-4+5)v=0.

Thus ALL eigenfunction Fredholm tests vanish, not just a two-phase projection. There is an exact nonlinear affine interior branch: set a>sqrt(5/6), c=(6-5/a²)^(-1/2), use the box (0,pi a)^2 times (0,pi c), and replace x,y,z by x/a,y/a,z/c in u,v. Its frequency remains sqrt(6), since 5/a²+1/c²=6, and c'(1)=-5. The supplied standard-library script checks the complete cube eigenvalue index set and exact rational squared-side identities.

Hostile physical audit: the box has corners, no actual exterior obstacle solution has been constructed, and the continued U is a finite standing-wave sum. It cannot equal the original plane plus an outgoing entire correction: if it did on all space, their difference would be an entire outgoing homogeneous Helmholtz field and would be zero by the energy/Rellich argument, whereas U has whole zero faces and the plane has no zero. No smoothing or free incident loading is proposed as a repair. This example only defeats the algebraic attempt to turn the interior affine constraints into a prohibition of every indefinite strain. It supplies neither an actual global exterior bounded component nor a second legal zero wall.

## H4. Failed repairs preserved

1. Finite-dimensional interior Cauchy data do not by dimension counting exclude one prescribed incoming vector. No regularity conversion from an atomic plane to an L2 angular density was proved. This initial route was abandoned without a physical theorem.
2. Basic frequency transversality duplicates phase030 in the nested case and is being generalized separately by A3. C1 keeps only the response-range, finite-jet quotient, common-similarity and affine-correction follow-through as its assigned output.
3. Replacing exact response range by its closure is unjustified. Compactness proves positive separation from each bounded control ball, not from the unrestricted range.
4. Turning (A4) into a bound on normal wall speeds requires a controlled trace extension on the ACTUAL possibly rough comparison geometry. No uniform estimate or contradiction was obtained.
5. The optional installed-package probe found no sympy module. No installation or alternate interpreter was attempted; the exact test uses Python standard-library fractions only.
